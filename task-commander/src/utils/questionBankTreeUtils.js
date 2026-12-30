import { SUBJECT_CONFIG, getTodayISO } from './examArenaUtils.js';

const CHAPTER_BRANCH_PALETTE = [
  '#6366f1',
  '#3b82f6',
  '#0ea5e9',
  '#10b981',
  '#14b8a6',
  '#f59e0b',
  '#ec4899',
  '#8b5cf6',
  '#f97316',
  '#06b6d4',
  '#ef4444',
];

const LATEX_SIGNAL_RE =
  /\\(?:frac|dfrac|tfrac|int|iint|iiint|oint|lim|sum|prod|sqrt|vec|hat|overline|underline|tan|sin|cos|sec|csc|cot|arcsin|arctan|ln|log|exp|infty|cdot|times|le|ge|ne|approx|equiv|partial|nabla|mathbb|mathcal|text|left|right|begin\{)/;

const CJK_RE = /[\u4e00-\u9fff]/;

/**
 * Ensures LaTeX strings from Question Bank JSONs render properly under KaTeX
 * even when raw entries omit outer $...$ delimiters.
 * Avoids wrapping mixed CJK prose wholesale inside $...$ (which breaks line wrapping and Markdown).
 */
export function ensureMathFormatting(raw, { displayBlock = false, allowMixedProse = false } = {}) {
  const s = String(raw || '').trim();
  if (!s) return '';
  if (s.includes('$')) return s;
  if (allowMixedProse && CJK_RE.test(s) && !s.includes('\\text{')) {
    return s;
  }
  if (LATEX_SIGNAL_RE.test(s)) {
    const clean = s.replace(/\r?\n/g, ' ');
    return displayBlock ? `$$\n${clean}\n$$` : `$${clean}$`;
  }
  return s;
}

/**
 * Normalizes a bank problem record across Calculus, CS, and English schemas.
 */
export function normalizeBankProblem(raw, subject) {
  const promptRaw = raw.prompt || raw.prompt_latex || '';
  const answerRaw = raw.answer || raw.answer_latex || '';
  const hasFullExplanation = Boolean(raw.explanation && String(raw.explanation).trim());
  const explanationRaw = hasFullExplanation ? raw.explanation : (raw.core_method || '');
  const coreMethodRaw = hasFullExplanation && raw.core_method ? String(raw.core_method) : '';
  const chapter = String(raw.chapter || '綜合錯題與考前筆記 (跨章節)').trim();
  const questionType = String(raw.question_type || '綜合題型').trim();
  return {
    id: String(raw.id || ''),
    subject,
    chapter,
    questionType,
    difficulty: String(raw.difficulty || 'Medium'),
    sourceType: String(raw.source_type || ''),
    sourcePdf: String(raw.source_pdf || ''),
    page: raw.page ?? '',
    passageId: raw.passage_id || raw.passageId || null,
    promptRaw: String(promptRaw),
    promptFormatted: ensureMathFormatting(promptRaw, { displayBlock: false }),
    rawOptions: Array.isArray(raw.options) ? raw.options : [],
    answerRaw: String(answerRaw),
    answerFormatted: ensureMathFormatting(answerRaw, { displayBlock: false }),
    explanationRaw: String(explanationRaw),
    explanationFormatted: ensureMathFormatting(explanationRaw, { displayBlock: false, allowMixedProse: true }),
    coreMethodRaw,
    coreMethodFormatted: ensureMathFormatting(coreMethodRaw, { displayBlock: false, allowMixedProse: true }),
    pitfallRaw: String(raw.pitfall || ''),
    pitfallFormatted: ensureMathFormatting(raw.pitfall || '', { displayBlock: false, allowMixedProse: true }),
    verified: Boolean(raw.sympy_verified ?? raw.python_verified ?? raw.verified ?? true),
  };
}

/**
 * Parses bank MCQ option strings like "A) foo", "(a) foo", "A. foo" into ExamArena option objects.
 * Returns { type: 'mcq' | 'fill', options: [...], answerKey: string }.
 */
export function parseBankOptions(rawOptions = [], rawAnswer = '') {
  const cleanedOpts = [];
  for (let i = 0; i < rawOptions.length; i += 1) {
    const item = rawOptions[i];
    if (item && typeof item === 'object' && item.key) {
      cleanedOpts.push({
        key: String(item.key).trim().toUpperCase(),
        text: ensureMathFormatting(item.text || ''),
      });
      continue;
    }
    const str = String(item || '').trim();
    if (!str) continue;
    const m = str.match(/^\(?([A-Ea-e])\)?[.)：:\s]+([\s\S]+)$/);
    if (m) {
      cleanedOpts.push({
        key: m[1].toUpperCase(),
        text: ensureMathFormatting(m[2].trim()),
      });
    } else {
      const fallbackKey = String.fromCharCode(65 + cleanedOpts.length);
      cleanedOpts.push({ key: fallbackKey, text: ensureMathFormatting(str) });
    }
  }

  const ansStr = String(rawAnswer || '').trim();
  if (cleanedOpts.length >= 2) {
    // Only auto-grade as MCQ when answer unambiguously picks a single option letter
    const multiMatch = ansStr.match(/\(?([A-Ea-e])\)?/g);
    const singlePrefixMatch = ansStr.match(/^\(?([A-Ea-e])\)?(?:[.)\s]|$)/);
    if (singlePrefixMatch && (!multiMatch || multiMatch.length === 1 || ansStr.length <= 4 || /^[A-Ea-e]\)/.test(ansStr))) {
      return {
        type: 'mcq',
        options: cleanedOpts,
        answerKey: singlePrefixMatch[1].toUpperCase(),
      };
    }
    // Also check "(A) xxx" single answer format cleanly without multi-answer ambiguity
    const leadOnly = ansStr.match(/^\(([A-Ea-e])\)\s+[^（(；;]+$/);
    if (leadOnly) {
      return {
        type: 'mcq',
        options: cleanedOpts,
        answerKey: leadOnly[1].toUpperCase(),
      };
    }
  }

  return {
    type: 'fill',
    options: [],
    answerKey: ensureMathFormatting(ansStr),
  };
}

function stripEnglishParen(ch) {
  return String(ch || '').replace(/\s*\([^)]*\)\s*$/, '').trim() || String(ch || '');
}

function matchDecayStatus(chapterLabel, subject, decayRows = []) {
  const norm = String(chapterLabel || '').toLowerCase();
  const hit = (decayRows || []).find((r) => {
    if (r.subject && r.subject !== subject) return false;
    const c = String(r.chapter || '').toLowerCase();
    return c === norm || c.includes(norm) || norm.includes(c);
  });
  return hit?.status || '🟡';
}

/**
 * Builds 3-level mindmap hierarchy: Subject -> Chapters -> Question Types.
 */
export function buildSubjectMindmapTree(bankData, decayRows = []) {
  if (!bankData || !Array.isArray(bankData.problems)) return null;
  const subject = bankData.subject || '微積分';
  const subjMeta = SUBJECT_CONFIG[subject] || { label: subject, color: '#6366f1', weight: 1 };

  const normalizedProblems = bankData.problems.map((p) => normalizeBankProblem(p, subject));
  const chapterOrder = Object.keys(bankData.chapterCounts || {});
  const chapterMap = new Map();

  for (const ch of chapterOrder) {
    chapterMap.set(ch, {
      chapter: ch,
      problems: [],
      typesMap: new Map(),
    });
  }

  for (const prob of normalizedProblems) {
    if (!chapterMap.has(prob.chapter)) {
      chapterMap.set(prob.chapter, {
        chapter: prob.chapter,
        problems: [],
        typesMap: new Map(),
      });
    }
    const chBucket = chapterMap.get(prob.chapter);
    chBucket.problems.push(prob);
    if (!chBucket.typesMap.has(prob.questionType)) {
      chBucket.typesMap.set(prob.questionType, []);
    }
    chBucket.typesMap.get(prob.questionType).push(prob);
  }

  const chapters = [];
  let idx = 0;
  for (const [chName, bucket] of chapterMap.entries()) {
    if (bucket.problems.length === 0) continue;
    const accentColor = CHAPTER_BRANCH_PALETTE[idx % CHAPTER_BRANCH_PALETTE.length];
    idx += 1;

    const types = Array.from(bucket.typesMap.entries())
      .map(([typeName, tProbs], tIdx) => {
        const hardCount = tProbs.filter((x) => x.difficulty === 'Hard').length;
        const trapCount = tProbs.filter((x) => x.difficulty === 'NTHU-CS Trap' || Boolean(x.pitfallRaw)).length;
        const hardTrapCount = tProbs.filter(
          (x) => x.difficulty === 'Hard' || x.difficulty === 'NTHU-CS Trap' || Boolean(x.pitfallRaw)
        ).length;
        return {
          id: `type::${subject}::${chName}::${tIdx}::${typeName}`,
          kind: 'type',
          label: typeName,
          chapterLabel: chName,
          accentColor,
          problemCount: tProbs.length,
          hardCount,
          trapCount,
          hardTrapCount,
          problems: tProbs,
        };
      })
      .sort((a, b) => b.problemCount - a.problemCount);

    const hardCount = bucket.problems.filter((x) => x.difficulty === 'Hard').length;
    const trapCount = bucket.problems.filter((x) => x.difficulty === 'NTHU-CS Trap' || Boolean(x.pitfallRaw)).length;
    const hardTrapCount = bucket.problems.filter(
      (x) => x.difficulty === 'Hard' || x.difficulty === 'NTHU-CS Trap' || Boolean(x.pitfallRaw)
    ).length;

    chapters.push({
      id: `chap::${subject}::${chName}`,
      kind: 'chapter',
      label: chName,
      shortLabel: stripEnglishParen(chName),
      status: matchDecayStatus(chName, subject, decayRows),
      accentColor,
      problemCount: bucket.problems.length,
      typeCount: types.length,
      hardCount,
      trapCount,
      hardTrapCount,
      types,
      problems: bucket.problems,
    });
  }

  const totalTypes = chapters.reduce((acc, c) => acc + c.typeCount, 0);
  const rootHardTrapCount = normalizedProblems.filter(
    (x) => x.difficulty === 'Hard' || x.difficulty === 'NTHU-CS Trap' || Boolean(x.pitfallRaw)
  ).length;

  return {
    id: `subj::${subject}`,
    kind: 'subject',
    subject,
    label: subjMeta.label || subject,
    color: subjMeta.color || '#6366f1',
    weight: subjMeta.weight || 1,
    totalProblems: normalizedProblems.length,
    totalChapters: chapters.length,
    totalTypes,
    hardTrapCount: rootHardTrapCount,
    totalErrata: Number(bankData.totalErrata || (bankData.errata || []).length || 0),
    totalConcepts: Number(bankData.totalConcepts || (bankData.key_concepts || []).length || 0),
    totalPdfs: Number(bankData.totalPdfs || (bankData.files || []).length || 0),
    passages: Array.isArray(bankData.passages) ? bankData.passages : [],
    chapters,
    problems: normalizedProblems,
  };
}

/**
 * Computes deterministic non-overlapping horizontal curved-tree coordinates (Left -> Right).
 */
export function computeMindmapLayout(tree, expandedChapterIds = new Set(), searchQuery = '') {
  if (!tree) {
    return {
      width: 900,
      height: 500,
      nodes: [],
      edges: [],
      matchedCount: 0,
    };
  }

  const q = String(searchQuery || '').trim().toLowerCase();
  const ROOT_X = 36;
  const ROOT_W = 216;
  const ROOT_H = 88;

  const CHAP_X = ROOT_X + ROOT_W + 98;
  const CHAP_W = 296;
  const CHAP_H = 56;

  const TYPE_X = CHAP_X + CHAP_W + 94;
  const TYPE_W = 278;
  const TYPE_H = 42;

  const TYPE_GAP = 12;
  const CHAP_GAP = 22;
  const PAD_Y = 36;
  const PAD_X = 48;

  const nodes = [];
  const edges = [];
  let cursorY = PAD_Y;
  let matchedCount = 0;

  const chapterBlocks = tree.chapters.map((chap) => {
    const chapTextMatch =
      !q ||
      chap.label.toLowerCase().includes(q) ||
      chap.shortLabel.toLowerCase().includes(q);
    const matchingTypes = chap.types.filter(
      (t) =>
        !q ||
        t.label.toLowerCase().includes(q) ||
        t.problems.some((p) => p.promptRaw.toLowerCase().includes(q))
    );
    const hasMatch = chapTextMatch || matchingTypes.length > 0;
    if (q && hasMatch) matchedCount += 1;

    // Expand if explicitly toggled OR if search matches a child type
    const isExpanded =
      expandedChapterIds.has(chap.id) || (Boolean(q) && matchingTypes.length > 0);
    const visibleTypes = isExpanded
      ? (q && !chapTextMatch ? matchingTypes : chap.types)
      : [];

    const typesBlockH =
      visibleTypes.length > 0
        ? visibleTypes.length * TYPE_H + (visibleTypes.length - 1) * TYPE_GAP
        : CHAP_H;
    const blockH = Math.max(CHAP_H, typesBlockH);

    const blockTop = cursorY;
    const chapY = blockTop + (blockH - CHAP_H) / 2;
    cursorY += blockH + CHAP_GAP;

    const chapNode = {
      ...chap,
      x: CHAP_X,
      y: chapY,
      width: CHAP_W,
      height: CHAP_H,
      isExpanded,
      isMatch: Boolean(q) && chapTextMatch,
      isDimmed: Boolean(q) && !hasMatch,
    };

    const typeNodes = visibleTypes.map((t, tIdx) => {
      const typesStartY = blockTop + (blockH - typesBlockH) / 2;
      const ty = typesStartY + tIdx * (TYPE_H + TYPE_GAP);
      const tMatch =
        !q ||
        t.label.toLowerCase().includes(q) ||
        t.problems.some((p) => p.promptRaw.toLowerCase().includes(q));
      return {
        ...t,
        x: TYPE_X,
        y: ty,
        width: TYPE_W,
        height: TYPE_H,
        isMatch: Boolean(q) && tMatch,
        isDimmed: Boolean(q) && !tMatch && !chapTextMatch,
      };
    });

    return { chapNode, typeNodes };
  });

  const contentBottom = Math.max(PAD_Y + ROOT_H, cursorY - CHAP_GAP + PAD_Y);
  const firstChapCenter =
    chapterBlocks.length > 0
      ? chapterBlocks[0].chapNode.y + CHAP_H / 2
      : contentBottom / 2;
  const lastChapCenter =
    chapterBlocks.length > 0
      ? chapterBlocks[chapterBlocks.length - 1].chapNode.y + CHAP_H / 2
      : contentBottom / 2;

  const rootCenterY = (firstChapCenter + lastChapCenter) / 2;
  const rootNode = {
    ...tree,
    x: ROOT_X,
    y: Math.max(PAD_Y, rootCenterY - ROOT_H / 2),
    width: ROOT_W,
    height: ROOT_H,
    isMatch: false,
    isDimmed: false,
  };
  nodes.push(rootNode);

  let maxRight = ROOT_X + ROOT_W + PAD_X;
  for (const { chapNode, typeNodes } of chapterBlocks) {
    nodes.push(chapNode);
    maxRight = Math.max(maxRight, chapNode.x + chapNode.width + PAD_X);

    const rx1 = rootNode.x + rootNode.width;
    const ry1 = rootNode.y + rootNode.height / 2;
    const cx2 = chapNode.x;
    const cy2 = chapNode.y + chapNode.height / 2;
    const midX1 = rx1 + (cx2 - rx1) * 0.52;
    edges.push({
      id: `edge::${rootNode.id}::${chapNode.id}`,
      fromId: rootNode.id,
      toId: chapNode.id,
      chapterId: chapNode.id,
      color: chapNode.accentColor,
      strokeWidth: 2.6,
      dimmed: chapNode.isDimmed,
      d: `M ${rx1} ${ry1} C ${midX1} ${ry1}, ${midX1} ${cy2}, ${cx2} ${cy2}`,
    });

    for (const tNode of typeNodes) {
      nodes.push(tNode);
      maxRight = Math.max(maxRight, tNode.x + tNode.width + PAD_X);
      const tx1 = chapNode.x + chapNode.width;
      const ty1 = chapNode.y + chapNode.height / 2;
      const tx2 = tNode.x;
      const ty2 = tNode.y + tNode.height / 2;
      const midX2 = tx1 + (tx2 - tx1) * 0.52;
      edges.push({
        id: `edge::${chapNode.id}::${tNode.id}`,
        fromId: chapNode.id,
        toId: tNode.id,
        chapterId: chapNode.id,
        typeId: tNode.id,
        color: chapNode.accentColor,
        strokeWidth: 2,
        dimmed: tNode.isDimmed,
        d: `M ${tx1} ${ty1} C ${midX2} ${ty1}, ${midX2} ${ty2}, ${tx2} ${ty2}`,
      });
    }
  }

  return {
    width: Math.max(920, maxRight),
    height: Math.max(460, contentBottom),
    nodes,
    edges,
    matchedCount,
  };
}

function shuffleArray(list) {
  const arr = [...list];
  for (let i = arr.length - 1; i > 0; i -= 1) {
    const j = Math.floor(Math.random() * (i + 1));
    [arr[i], arr[j]] = [arr[j], arr[i]];
  }
  return arr;
}

/**
 * Generates an interactive ExamArena-compatible exam session from any node's problem pool.
 */
export function buildCustomDrillExam({
  subject,
  nodeTitle,
  problems = [],
  passages = [],
  count = 10,
  difficultyFilter = 'all',
  prioritizeMistakes = true,
  timedMode = true,
  mistakeBank = [],
}) {
  let pool = [...problems];
  if (difficultyFilter === 'hard_trap') {
    const filtered = pool.filter(
      (p) => p.difficulty === 'Hard' || p.difficulty === 'NTHU-CS Trap'
    );
    if (filtered.length > 0) pool = filtered;
  } else if (difficultyFilter === 'trap_only') {
    const filtered = pool.filter(
      (p) => p.difficulty === 'NTHU-CS Trap' || Boolean(p.pitfallRaw)
    );
    if (filtered.length > 0) pool = filtered;
  }

  const targetCount = Math.max(1, Math.min(Number(count || 10), pool.length));
  const unresolvedPrompts = new Set(
    (mistakeBank || [])
      .filter((m) => !m.resolved && m.subject === subject)
      .map((m) => String(m.question?.prompt || '').slice(0, 40))
  );

  let selected = [];
  if (prioritizeMistakes && unresolvedPrompts.size > 0) {
    const priority = shuffleArray(
      pool.filter((p) => unresolvedPrompts.has(p.promptRaw.slice(0, 40)))
    );
    const rest = shuffleArray(
      pool.filter((p) => !unresolvedPrompts.has(p.promptRaw.slice(0, 40)))
    );
    selected = [...priority, ...rest].slice(0, targetCount);
  } else {
    selected = shuffleArray(pool).slice(0, targetCount);
  }

  const ptsEach = Math.floor(100 / targetCount);
  const remainderPts = 100 - ptsEach * targetCount;

  const usedPassageIds = new Set(
    selected.map((p) => p.passageId).filter(Boolean)
  );
  const includedPassages = (passages || []).filter((ps) =>
    usedPassageIds.has(ps.id)
  );

  const questions = selected.map((prob, idx) => {
    const { type, options, answerKey } = parseBankOptions(
      prob.rawOptions,
      prob.answerRaw
    );
    const points = ptsEach + (idx < remainderPts ? 1 : 0);
    const cleanAnsForAccept = String(prob.answerRaw || '')
      .replace(/^\$|\$$/g, '')
      .trim();

    return {
      id: `drill-q-${idx + 1}-${prob.id || idx}`,
      number: idx + 1,
      sectionId: 'drill-sec-1',
      passageId: prob.passageId || null,
      type,
      points,
      chapter: prob.chapter,
      subtopic: `${prob.questionType}${prob.id ? `（${prob.id}）` : ''}`,
      difficulty: prob.difficulty || 'Medium',
      isSpacedRecall: Boolean(prob.pitfallRaw),
      prompt: prob.promptFormatted,
      options,
      answer: answerKey,
      acceptableAnswers:
        type === 'mcq'
          ? [answerKey]
          : [...new Set([answerKey, prob.answerRaw, cleanAnsForAccept].filter(Boolean))],
      solution:
        prob.explanationFormatted ||
        `來源：\`${prob.sourcePdf}\`${prob.page ? ` p.${prob.page}` : ''}。`,
      coreFormula: [
        prob.coreMethodFormatted || '',
        prob.sourcePdf
          ? `題源：\`${prob.sourcePdf}\`${prob.page ? `（p.${prob.page}）` : ''}`
          : '',
      ]
        .filter(Boolean)
        .join('\n\n'),
      pitfall: prob.pitfallFormatted || '',
      mnemonic: '',
    };
  });

  const minsPerQ = subject === '微積分' ? 6 : 3;
  const timeLimitMinutes = timedMode
    ? Math.min(100, Math.max(5, targetCount * minsPerQ))
    : 180;

  return {
    schemaVersion: '1.0',
    id: `bank-drill-${subject}-${Date.now()}`,
    title: `${subject} 題庫抽題實戰：${nodeTitle} (${targetCount} 題)`,
    subject,
    track: 'UST_A4_NTHU_CS',
    mode: 'bank_drill',
    createdAt: getTodayISO(),
    timeLimitMinutes,
    totalPoints: 100,
    targetScore: 90,
    examWeight: SUBJECT_CONFIG[subject]?.weight || 1,
    instructions: `本次隨機自「${subject} / ${nodeTitle}」抽出 ${targetCount} 題${timedMode ? `（限時 ${timeLimitMinutes} 分鐘）` : '（自由不限時練習）'}。作答完畢後可對照詳解、進行填空自評並一鍵同步至錯題本與記憶衰減追蹤。`,
    passages: includedPassages,
    sections: [
      {
        id: 'drill-sec-1',
        title: `精選隨機抽題區（共 ${targetCount} 題，滿分 100 分）`,
        description: `篩選範圍：${nodeTitle}`,
      },
    ],
    questions,
  };
}

