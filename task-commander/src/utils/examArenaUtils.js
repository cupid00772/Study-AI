export const ARENA_STATE_SCHEMA_VERSION = 2;

export const ARENA_PATHS = {
  HISTORY_JSON: 'Test_Bank/Exam_paper/Transfer/exam_arena_history.json',
  CONSOLIDATED_STATUS: 'Test_Bank/Exam_paper/Transfer/Consolidated_Learning_Status.md',
  FLASHCARDS: 'Review_Dashboard/Active_Recall_Flashcards.md',
  SUBJECT_STATUS: {
    微積分: 'Test_Bank/Exam_paper/Transfer/微積分/Learning_Status.md',
    計算機概論: 'Test_Bank/Exam_paper/Transfer/計算機概論/Learning_Status.md',
    英文: 'Test_Bank/Exam_paper/Transfer/UST_Transfer_English/Learning_Status.md',
  },
  SUBJECT_REVIEW: {
    微積分: 'Review_Dashboard/Calculus_Review.md',
    計算機概論: 'Review_Dashboard/CS_Review.md',
    英文: 'Review_Dashboard/English_Review.md',
  },
  QUESTION_BANKS: {
    微積分: 'Test_Bank/Question_Bank/Transfer/微積分/notability_calculus_bank.json',
    計算機概論: 'Test_Bank/Question_Bank/Transfer/計算機概論/notability_cs_bank.json',
    英文: 'Test_Bank/Question_Bank/Transfer/英文/ust_english_bank.json',
  },
};

export const SUBJECT_CONFIG = {
  微積分: {
    key: '微積分',
    label: '微積分',
    weight: 2,
    baseline115: 84,
    target116: 94,
    defaultHalfLife: 10,
    color: '#4f46e5',
  },
  計算機概論: {
    key: '計算機概論',
    label: '計算機概論',
    weight: 2,
    baseline115: 80,
    target116: 92,
    defaultHalfLife: 7,
    color: '#059669',
  },
  英文: {
    key: '英文',
    label: '英文',
    weight: 1,
    baseline115: 80,
    target116: 92,
    defaultHalfLife: 5,
    color: '#d97706',
  },
};

export const CONFIDENCE_OPTIONS = [
  { id: 'confident', label: '會寫', shortLabel: '會寫', tone: 'emerald' },
  { id: 'guessed', label: '靠猜', shortLabel: '靠猜', tone: 'amber' },
  { id: 'forgot', label: '忘記公式 / 定義', shortLabel: '忘記', tone: 'danger' },
];

export const MODE_LABELS = {
  diagnostic: '喚醒診斷卷',
  mock: '全真模擬卷',
  targeted: '弱點打擊卷',
  sweep: '章節掃題卷',
  micro_drill: '高頻微訓練',
  spaced_recall: '回馬槍專卷',
  mistake_retry: '錯題重練',
  bank_drill: '題庫樹狀抽題',
};

export function getTodayISO() {
  const d = new Date();
  const y = d.getFullYear();
  const m = String(d.getMonth() + 1).padStart(2, '0');
  const day = String(d.getDate()).padStart(2, '0');
  return `${y}-${m}-${day}`;
}

export function addDaysISO(dateStr, days) {
  const base = dateStr ? new Date(`${dateStr}T00:00:00`) : new Date();
  if (Number.isNaN(base.getTime())) return getTodayISO();
  base.setDate(base.getDate() + Number(days || 0));
  const y = base.getFullYear();
  const m = String(base.getMonth() + 1).padStart(2, '0');
  const day = String(base.getDate()).padStart(2, '0');
  return `${y}-${m}-${day}`;
}

export function diffDaysFromToday(dateStr) {
  if (!dateStr) return 999;
  const parsed = new Date(`${String(dateStr).trim()}T00:00:00`);
  if (Number.isNaN(parsed.getTime())) return 999;
  const today = new Date(`${getTodayISO()}T00:00:00`);
  return Math.max(0, Math.round((today.getTime() - parsed.getTime()) / (1000 * 60 * 60 * 24)));
}

export function formatSeconds(totalSeconds) {
  const s = Math.max(0, Math.floor(totalSeconds || 0));
  const mins = Math.floor(s / 60);
  const secs = s % 60;
  return `${String(mins).padStart(2, '0')}:${String(secs).padStart(2, '0')}`;
}

export function normalizeAnswerText(val) {
  return String(val || '')
    .trim()
    .toLowerCase()
    .replace(/\s+/g, '');
}

export function suggestFillSelfGrade(question, userAnswer) {
  const normUser = normalizeAnswerText(userAnswer);
  if (!normUser) return null;
  const candidates = [question.answer, ...(Array.isArray(question.acceptableAnswers) ? question.acceptableAnswers : [])]
    .filter(Boolean)
    .map(normalizeAnswerText);
  if (candidates.includes(normUser)) return 'correct';
  return null;
}

export function gradeQuestionItem(question, response = {}) {
  const pts = Number(question.points || 0);
  const userAnswer = String(response.answer || '').trim();
  const confidence = response.confidence || null;

  if (question.type === 'mcq') {
    const isCorrect =
      userAnswer !== '' &&
      normalizeAnswerText(userAnswer) === normalizeAnswerText(question.answer);
    return {
      status: isCorrect ? 'correct' : 'wrong',
      earnedPoints: isCorrect ? pts : 0,
      maxPoints: pts,
      needsManualGrade: false,
      isBlindSpot: !isCorrect || confidence === 'guessed' || confidence === 'forgot',
      confidence,
    };
  }

  const sg = response.selfGrade || null;
  if (sg === 'correct') {
    return {
      status: 'correct',
      earnedPoints: pts,
      maxPoints: pts,
      needsManualGrade: false,
      isBlindSpot: confidence === 'guessed' || confidence === 'forgot',
      confidence,
    };
  }
  if (sg === 'partial') {
    return {
      status: 'partial',
      earnedPoints: Math.round(pts * 0.5 * 10) / 10,
      maxPoints: pts,
      needsManualGrade: false,
      isBlindSpot: true,
      confidence,
    };
  }
  if (sg === 'wrong') {
    return {
      status: 'wrong',
      earnedPoints: 0,
      maxPoints: pts,
      needsManualGrade: false,
      isBlindSpot: true,
      confidence,
    };
  }

  return {
    status: 'pending',
    earnedPoints: 0,
    maxPoints: pts,
    needsManualGrade: true,
    isBlindSpot: userAnswer === '' || confidence === 'guessed' || confidence === 'forgot',
    confidence,
  };
}

export function gradeExamSession(exam, responses = {}) {
  const questions = Array.isArray(exam?.questions) ? exam.questions : [];
  let earnedPoints = 0;
  let maxPoints = 0;
  let correctCount = 0;
  let partialCount = 0;
  let wrongCount = 0;
  let pendingCount = 0;

  const confidenceStats = {
    confidentCorrect: 0,
    guessedCorrect: 0,
    forgotCount: 0,
    untaggedCount: 0,
  };

  const perQuestion = {};
  const blindSpotQuestions = [];

  for (const q of questions) {
    const resp = responses[q.id] || {};
    const graded = gradeQuestionItem(q, resp);
    perQuestion[q.id] = graded;

    earnedPoints += graded.earnedPoints;
    maxPoints += graded.maxPoints;

    if (graded.status === 'correct') correctCount += 1;
    else if (graded.status === 'partial') partialCount += 1;
    else if (graded.status === 'wrong') wrongCount += 1;
    else pendingCount += 1;

    if (!resp.confidence) confidenceStats.untaggedCount += 1;
    if (resp.confidence === 'forgot') confidenceStats.forgotCount += 1;
    if (graded.status === 'correct' && resp.confidence === 'confident') {
      confidenceStats.confidentCorrect += 1;
    }
    if (graded.status === 'correct' && resp.confidence === 'guessed') {
      confidenceStats.guessedCorrect += 1;
    }

    if (graded.isBlindSpot) {
      blindSpotQuestions.push({
        question: q,
        response: resp,
        graded,
      });
    }
  }

  const percentage = maxPoints > 0 ? Math.round((earnedPoints / maxPoints) * 1000) / 10 : 0;

  return {
    earnedPoints: Math.round(earnedPoints * 10) / 10,
    maxPoints,
    percentage,
    correctCount,
    partialCount,
    wrongCount,
    pendingCount,
    confidenceStats,
    perQuestion,
    blindSpotQuestions,
  };
}

export function computeWeightedProjection(history = []) {
  const latestBySubject = {};
  for (const entry of history) {
    const subj = entry.subject;
    if (!SUBJECT_CONFIG[subj]) continue;
    if (entry.mode === 'mistake_retry') continue;
    if (!latestBySubject[subj]) {
      latestBySubject[subj] = entry.percentage;
    }
  }

  const calc = latestBySubject['微積分'] ?? SUBJECT_CONFIG['微積分'].baseline115;
  const cs = latestBySubject['計算機概論'] ?? SUBJECT_CONFIG['計算機概論'].baseline115;
  const eng = latestBySubject['英文'] ?? SUBJECT_CONFIG['英文'].baseline115;

  const weightedTotal = Math.round((calc * 2 + cs * 2 + eng * 1) * 10) / 10;

  return {
    scores: { 微積分: calc, 計算機概論: cs, 英文: eng },
    hasLiveAttempt: {
      微積分: latestBySubject['微積分'] !== undefined,
      計算機概論: latestBySubject['計算機概論'] !== undefined,
      英文: latestBySubject['英文'] !== undefined,
    },
    weightedTotal,
    cutoff115Regular: 442,
    cutoff115Waitlist: 416,
    target116Safe: 454,
  };
}

export function parseConsolidatedLearningStatus(mdText) {
  if (!mdText) return [];
  const lines = mdText.split(/\r?\n/);
  const rows = [];
  let currentSubject = '其他';

  for (const line of lines) {
    const headingMatch = line.match(/^##\s+.*?(微積分|計算機概論|英文)/);
    if (headingMatch) {
      currentSubject = headingMatch[1];
      continue;
    }
    if (!line.trim().startsWith('|')) continue;
    if (/^\|\s*:?---/.test(line.trim())) continue;

    const cells = line
      .split('|')
      .slice(1, -1)
      .map((c) => c.trim());
    if (cells.length < 7) continue;
    if (cells[0].includes('章節') && cells[1].includes('狀態')) continue;

    const chapter = cells[0].replace(/\*\*/g, '').trim();
    const status = cells[1];
    const lastReviewed = cells[2];
    const halfLifeDays = Number(cells[3]) || (SUBJECT_CONFIG[currentSubject]?.defaultHalfLife ?? 7);
    const nextReviewDate = cells[4];
    const stability = cells[5];
    const notes = cells[6];
    const daysSince = diffDaysFromToday(lastReviewed);
    const decayRatio = halfLifeDays > 0 ? daysSince / halfLifeDays : 1;
    const isOverdue = daysSince >= halfLifeDays || status.includes('🔴');

    rows.push({
      id: `${currentSubject}::${chapter}`,
      subject: currentSubject,
      chapter,
      status,
      lastReviewed,
      halfLifeDays,
      nextReviewDate,
      stability,
      notes,
      daysSince,
      decayRatio,
      isOverdue,
    });
  }

  return rows;
}

export function computeChapterUpdatesFromGrade(exam, responses, gradeResult) {
  const questions = Array.isArray(exam?.questions) ? exam.questions : [];
  const byChapter = new Map();

  for (const q of questions) {
    const chap = String(q.chapter || '').trim();
    if (!chap) continue;
    if (!byChapter.has(chap)) {
      byChapter.set(chap, {
        chapter: chap,
        total: 0,
        correct: 0,
        wrong: 0,
        guessed: 0,
        forgot: 0,
        pitfalls: [],
      });
    }
    const bucket = byChapter.get(chap);
    const g = gradeResult.perQuestion[q.id];
    const resp = responses[q.id] || {};
    bucket.total += 1;
    if (g?.status === 'correct') bucket.correct += 1;
    else if (g?.status === 'wrong' || g?.status === 'partial') bucket.wrong += 1;
    if (resp.confidence === 'guessed') bucket.guessed += 1;
    if (resp.confidence === 'forgot') bucket.forgot += 1;
    if (g?.isBlindSpot && q.subtopic) {
      bucket.pitfalls.push(q.subtopic);
    }
  }

  const today = getTodayISO();
  const baseHalfLife = SUBJECT_CONFIG[exam?.subject]?.defaultHalfLife ?? 7;
  const updates = [];

  for (const [, b] of byChapter.entries()) {
    let status = '🟢';
    let halfLife = baseHalfLife * 2;
    let stability = '穩固';

    if (b.wrong > 0 || b.forgot > 0) {
      status = '🔴';
      halfLife = Math.max(3, Math.floor(baseHalfLife * 0.5));
      stability = b.forgot > 0 ? '脆化' : '波動';
    } else if (b.guessed > 0) {
      status = '🟡';
      halfLife = baseHalfLife;
      stability = '波動';
    }

    const nextReviewDate = addDaysISO(today, halfLife);
    const uniquePitfalls = [...new Set(b.pitfalls)].slice(0, 3);
    const noteAppend =
      uniquePitfalls.length > 0
        ? `[${today} 刷題待補] ${uniquePitfalls.join('、')}`
        : `[${today} 刷題通過] ${b.correct}/${b.total} 穩固`;

    updates.push({
      chapter: b.chapter,
      status,
      lastReviewed: today,
      halfLifeDays: halfLife,
      nextReviewDate,
      stability,
      noteAppend,
    });
  }

  return updates;
}

export function updateLearningStatusMarkdown(mdText, updates = []) {
  if (!mdText || updates.length === 0) return mdText;
  const lines = mdText.split(/\r?\n/);

  const matchChapter = (cellChapter, targetChapter) => {
    const a = cellChapter.replace(/\*\*/g, '').trim().toLowerCase();
    const b = targetChapter.replace(/\*\*/g, '').trim().toLowerCase();
    return a === b || a.includes(b) || b.includes(a);
  };

  const nextLines = lines.map((line) => {
    if (!line.trim().startsWith('|') || /^\|\s*:?---/.test(line.trim())) return line;
    const cells = line.split('|').slice(1, -1).map((c) => c.trim());
    if (cells.length < 7) return line;
    if (cells[0].includes('章節') && cells[1].includes('狀態')) return line;

    const hit = updates.find((u) => matchChapter(cells[0], u.chapter));
    if (!hit) return line;

    const oldNotes = cells[6] || '';
    const mergedNotes = oldNotes.includes(hit.noteAppend)
      ? oldNotes
      : oldNotes
        ? `${oldNotes}；${hit.noteAppend}`
        : hit.noteAppend;

    return `| ${cells[0]} | ${hit.status} | ${hit.lastReviewed} | ${hit.halfLifeDays} | ${hit.nextReviewDate} | ${hit.stability} | ${mergedNotes} |`;
  });

  return nextLines.join('\n');
}

export function buildFlashcardAppendBlock(exam, blindSpotQuestions = []) {
  if (!blindSpotQuestions || blindSpotQuestions.length === 0) return '';
  const today = getTodayISO();
  const rows = blindSpotQuestions.map((item, idx) => {
    const q = item.question;
    const tag = `${exam.subject || 'Exam'}-${today.slice(5)}-${idx + 1}`;
    const promptText = String(q.subtopic || q.chapter || `Q${q.number}`).replace(/\|/g, '/');
    const core = String(q.mnemonic || q.coreFormula || q.pitfall || q.answer || '')
      .replace(/\r?\n/g, ' ')
      .replace(/\|/g, '/');
    return `| ${tag} | **${promptText}**（${q.chapter || ''}） | ${core} |`;
  });

  return [
    '',
    `## 🔁 刷題戰情室自動萃取：${exam.title} (${today})`,
    '',
    '| # | 主動回憶提問 (Prompt) | 精準答案與一句話口訣 (Answer & Mnemonic) |',
    '| :-: | :--- | :--- |',
    ...rows,
    '',
  ].join('\n');
}

// ============================================================================
// Cross-platform Arena State Persistence & Union Merge Helpers
// ============================================================================

function parseIsoMs(val) {
  if (!val) return 0;
  const ms = Date.parse(String(val));
  return Number.isFinite(ms) ? ms : 0;
}

export function createEmptyArenaState() {
  return {
    schemaVersion: ARENA_STATE_SCHEMA_VERSION,
    updatedAt: null,
    history: [],
    mistakes: [],
    drafts: {},
    reviewDrafts: {},
    deletedDrafts: {},
    deletedReviewDrafts: {},
  };
}

function normalizeReviewDraftEntry(entry) {
  if (!entry || typeof entry !== 'object') return null;
  const examObj = entry.exam || entry.examSnapshot || null;
  const examId = String(entry.examId || examObj?.id || '').trim();
  const attemptId = String(entry.attemptId || (examId ? `rev-${examId}` : '')).trim();
  if (!attemptId) return null;
  const savedAt = entry.savedAt || new Date().toISOString();
  const isSynthetic = !entry.relativePath || String(examId).startsWith('mistake-retry-') || String(examId).startsWith('bank-drill-');
  return {
    attemptId,
    examId,
    examTitle: entry.examTitle || examObj?.title || '未命名試卷',
    subject: entry.subject || examObj?.subject || '其他',
    relativePath: entry.relativePath || '',
    // Keep exam snapshot so cross-device resume works even when .exam.json isn't present locally
    examSnapshot: entry.examSnapshot || (isSynthetic ? examObj : null) || examObj || null,
    responses: entry.responses && typeof entry.responses === 'object' ? entry.responses : {},
    flaggedIds: Array.isArray(entry.flaggedIds) ? entry.flaggedIds : [],
    eliminated: entry.eliminated && typeof entry.eliminated === 'object' ? entry.eliminated : {},
    elapsedSeconds: Number(entry.elapsedSeconds || 0),
    reviewFilter: entry.reviewFilter || 'all',
    pendingCount: Number.isFinite(Number(entry.pendingCount)) ? Number(entry.pendingCount) : 0,
    savedAt,
  };
}

function normalizeTakingDraftEntry(entry, fallbackExamId = '') {
  if (!entry || typeof entry !== 'object') return null;
  const examId = String(entry.examId || entry.examSnapshot?.id || fallbackExamId || '').trim();
  if (!examId) return null;
  const savedAt = entry.savedAt || new Date().toISOString();
  const isSynthetic = !entry.relativePath || examId.startsWith('mistake-retry-') || examId.startsWith('bank-drill-');
  return {
    examId,
    examTitle: entry.examTitle || entry.examSnapshot?.title || '',
    subject: entry.subject || entry.examSnapshot?.subject || '',
    relativePath: entry.relativePath || '',
    examSnapshot: entry.examSnapshot || (isSynthetic && entry.exam ? entry.exam : null),
    currentIndex: Math.max(0, Number(entry.currentIndex || 0)),
    responses: entry.responses && typeof entry.responses === 'object' ? entry.responses : {},
    flaggedIds: Array.isArray(entry.flaggedIds) ? entry.flaggedIds : [],
    eliminated: entry.eliminated && typeof entry.eliminated === 'object' ? entry.eliminated : {},
    secondsLeft: typeof entry.secondsLeft === 'number' ? entry.secondsLeft : undefined,
    elapsedSeconds: Number(entry.elapsedSeconds || 0),
    savedAt,
  };
}

export function normalizeArenaStatePayload(raw = {}) {
  if (!raw || typeof raw !== 'object') return createEmptyArenaState();
  const history = Array.isArray(raw.history) ? raw.history.filter((h) => h && h.id) : [];
  const mistakes = Array.isArray(raw.mistakes) ? raw.mistakes.filter((m) => m && m.key) : [];

  const drafts = {};
  if (raw.drafts && typeof raw.drafts === 'object' && !Array.isArray(raw.drafts)) {
    for (const [k, v] of Object.entries(raw.drafts)) {
      const norm = normalizeTakingDraftEntry(v, k);
      if (norm) drafts[norm.examId] = norm;
    }
  }

  const reviewDrafts = {};
  if (raw.reviewDrafts && typeof raw.reviewDrafts === 'object' && !Array.isArray(raw.reviewDrafts)) {
    for (const [, v] of Object.entries(raw.reviewDrafts)) {
      const norm = normalizeReviewDraftEntry(v);
      if (norm) reviewDrafts[norm.attemptId] = norm;
    }
  }
  // Backward-compat: migrate legacy single reviewDraft object
  if (raw.legacyReviewDraft && typeof raw.legacyReviewDraft === 'object') {
    const norm = normalizeReviewDraftEntry(raw.legacyReviewDraft);
    if (norm && !reviewDrafts[norm.attemptId]) {
      reviewDrafts[norm.attemptId] = norm;
    }
  }

  const deletedDrafts = raw.deletedDrafts && typeof raw.deletedDrafts === 'object' ? { ...raw.deletedDrafts } : {};
  const deletedReviewDrafts = raw.deletedReviewDrafts && typeof raw.deletedReviewDrafts === 'object' ? { ...raw.deletedReviewDrafts } : {};

  return {
    schemaVersion: ARENA_STATE_SCHEMA_VERSION,
    updatedAt: raw.updatedAt || null,
    history,
    mistakes,
    drafts,
    reviewDrafts,
    deletedDrafts,
    deletedReviewDrafts,
  };
}

export function isSyntheticExam(exam, relativePath = '') {
  const rel = String(relativePath || '').trim();
  const examId = String(exam?.id || '').trim();
  return (
    !rel ||
    rel.startsWith('imported/') ||
    examId.startsWith('mistake-retry-') ||
    examId.startsWith('bank-drill-')
  );
}

function sanitizeAttemptResponses(responses) {
  if (!responses || typeof responses !== 'object') return {};
  const clean = {};
  for (const [qId, raw] of Object.entries(responses)) {
    if (!raw || typeof raw !== 'object') continue;
    const entry = {};
    if (raw.answer !== undefined && raw.answer !== null && String(raw.answer) !== '') {
      entry.answer = String(raw.answer);
    }
    if (raw.confidence) entry.confidence = raw.confidence;
    if (raw.selfGrade) entry.selfGrade = raw.selfGrade;
    if (raw.scratchpad && String(raw.scratchpad).trim() !== '') {
      entry.scratchpad = String(raw.scratchpad);
    }
    if (Object.keys(entry).length > 0) {
      clean[qId] = entry;
    }
  }
  return clean;
}

function sanitizeEliminatedMap(eliminated) {
  if (!eliminated || typeof eliminated !== 'object') return {};
  const clean = {};
  for (const [qId, list] of Object.entries(eliminated)) {
    if (Array.isArray(list) && list.length > 0) {
      clean[qId] = [...new Set(list.map(String))];
    }
  }
  return clean;
}

export function buildQuestionSummaries(exam, responses = {}, grade = null, flaggedIds = []) {
  const questions = Array.isArray(exam?.questions) ? exam.questions : [];
  if (questions.length === 0) return [];
  const resolvedGrade = grade || gradeExamSession(exam, responses);
  const flaggedSet = new Set(Array.isArray(flaggedIds) ? flaggedIds : []);

  return questions.map((q) => {
    const resp = responses?.[q.id] || {};
    const g = resolvedGrade?.perQuestion?.[q.id] || gradeQuestionItem(q, resp);
    return {
      id: q.id,
      number: q.number,
      type: q.type || 'mcq',
      points: Number(q.points || 0),
      chapter: q.chapter || '',
      subtopic: q.subtopic || '',
      answer: q.answer ?? '',
      userAnswer: String(resp.answer || ''),
      confidence: resp.confidence || null,
      selfGrade: resp.selfGrade || null,
      scratchpad: resp.scratchpad || '',
      status: g.status,
      earnedPoints: g.earnedPoints,
      maxPoints: g.maxPoints,
      isBlindSpot: Boolean(g.isBlindSpot),
      flagged: flaggedSet.has(q.id),
    };
  });
}

function mergeHistoryEntry(older, newer) {
  const merged = { ...older, ...newer };
  const olderRespKeys = older?.responses && typeof older.responses === 'object' ? Object.keys(older.responses) : [];
  const newerRespKeys = newer?.responses && typeof newer.responses === 'object' ? Object.keys(newer.responses) : [];
  if (newer?.responses === undefined || (newerRespKeys.length === 0 && olderRespKeys.length > 0)) {
    if (older?.responses !== undefined) merged.responses = older.responses;
  }
  if (!merged.examSnapshot && older?.examSnapshot) {
    merged.examSnapshot = older.examSnapshot;
  }
  if (
    (!Array.isArray(merged.questionSummaries) || merged.questionSummaries.length === 0) &&
    Array.isArray(older?.questionSummaries) &&
    older.questionSummaries.length > 0
  ) {
    merged.questionSummaries = older.questionSummaries;
  }
  if (
    (!Array.isArray(merged.flaggedIds) || merged.flaggedIds.length === 0) &&
    Array.isArray(older?.flaggedIds) &&
    older.flaggedIds.length > 0
  ) {
    merged.flaggedIds = older.flaggedIds;
  }
  const olderElimKeys = older?.eliminated && typeof older.eliminated === 'object' ? Object.keys(older.eliminated) : [];
  const newerElimKeys = newer?.eliminated && typeof newer.eliminated === 'object' ? Object.keys(newer.eliminated) : [];
  if (newerElimKeys.length === 0 && olderElimKeys.length > 0) {
    merged.eliminated = older.eliminated;
  }
  return merged;
}

export function mergeArenaHistory(localList = [], remoteList = [], maxItems = 200) {
  const byId = new Map();
  const getTime = (item) => parseIsoMs(item?.updatedAt || item?.timestamp || item?.date);

  const ingest = (list, isRemote) => {
    for (const item of list || []) {
      if (!item || !item.id) continue;
      const existing = byId.get(item.id);
      if (!existing) {
        byId.set(item.id, item);
      } else {
        const tNew = getTime(item);
        const tOld = getTime(existing);
        if (tNew > tOld) {
          byId.set(item.id, mergeHistoryEntry(existing, item));
        } else if (tNew === tOld) {
          const newGraded = item.status === 'graded' || (Number(item.pendingCount ?? 0) === 0 && Number(existing.pendingCount ?? 0) > 0);
          const oldGraded = existing.status === 'graded' || (Number(existing.pendingCount ?? 0) === 0 && Number(item.pendingCount ?? 0) > 0);
          if (newGraded && !oldGraded) {
            byId.set(item.id, mergeHistoryEntry(existing, item));
          } else if (isRemote && !oldGraded && item.learningStatusSynced && !existing.learningStatusSynced) {
            byId.set(item.id, mergeHistoryEntry(existing, item));
          } else {
            // Still backfill missing detailed snapshots/responses from sibling record at same timestamp
            byId.set(item.id, mergeHistoryEntry(item, existing));
          }
        } else {
          // Existing is newer, but preserve detailed fields if only the older copy carries them
          byId.set(item.id, mergeHistoryEntry(item, existing));
        }
      }
    }
  };

  ingest(localList, false);
  ingest(remoteList, true);

  return Array.from(byId.values())
    .sort((a, b) => getTime(b) - getTime(a))
    .slice(0, maxItems);
}

export function mergeArenaMistakes(localList = [], remoteList = []) {
  const byKey = new Map();
  const getTime = (item) => parseIsoMs(item?.updatedAt || item?.resolvedAt || item?.lastMissedAt);

  const ingest = (list) => {
    for (const item of list || []) {
      if (!item || !item.key) continue;
      const existing = byKey.get(item.key);
      if (!existing) {
        byKey.set(item.key, item);
      } else {
        const tNew = getTime(item);
        const tOld = getTime(existing);
        const mergedAttemptIds = Array.from(
          new Set([
            ...(Array.isArray(existing.recordedAttemptIds) ? existing.recordedAttemptIds : []),
            ...(Array.isArray(item.recordedAttemptIds) ? item.recordedAttemptIds : []),
          ])
        ).slice(-50);
        const missCount = Math.max(
          Number(existing.missCount || 0),
          Number(item.missCount || 0),
          mergedAttemptIds.length
        );
        const winner = tNew >= tOld ? { ...existing, ...item } : { ...item, ...existing };
        byKey.set(item.key, {
          ...winner,
          missCount,
          recordedAttemptIds: mergedAttemptIds,
        });
      }
    }
  };

  ingest(localList);
  ingest(remoteList);

  return Array.from(byKey.values()).sort((a, b) =>
    String(b.lastMissedAt || '').localeCompare(String(a.lastMissedAt || ''))
  );
}

function mergeTombstoneMaps(localMap = {}, remoteMap = {}, maxEntries = 200) {
  const merged = {};
  const keys = new Set([...Object.keys(localMap || {}), ...Object.keys(remoteMap || {})]);
  for (const k of keys) {
    const tL = parseIsoMs(localMap?.[k]);
    const tR = parseIsoMs(remoteMap?.[k]);
    const maxT = Math.max(tL, tR);
    if (maxT > 0) merged[k] = new Date(maxT).toISOString();
  }
  const sorted = Object.entries(merged)
    .sort((a, b) => parseIsoMs(b[1]) - parseIsoMs(a[1]))
    .slice(0, maxEntries);
  return Object.fromEntries(sorted);
}

function mergeTimestampedMap(localMap = {}, remoteMap = {}, tombstones = {}, maxEntries = 50) {
  const merged = {};
  const keys = new Set([...Object.keys(localMap || {}), ...Object.keys(remoteMap || {})]);
  for (const k of keys) {
    const tombMs = parseIsoMs(tombstones?.[k]);
    const lEntry = localMap?.[k] || null;
    const rEntry = remoteMap?.[k] || null;
    const tL = parseIsoMs(lEntry?.savedAt);
    const tR = parseIsoMs(rEntry?.savedAt);

    let winner = null;
    if (lEntry && rEntry) {
      winner = tR > tL ? rEntry : lEntry;
    } else {
      winner = lEntry || rEntry;
    }
    if (!winner) continue;
    const winnerMs = parseIsoMs(winner.savedAt);
    if (tombMs > 0 && tombMs >= winnerMs) continue;
    merged[k] = winner;
  }

  const sorted = Object.entries(merged)
    .sort((a, b) => parseIsoMs(b[1]?.savedAt) - parseIsoMs(a[1]?.savedAt))
    .slice(0, maxEntries);
  return Object.fromEntries(sorted);
}

export function mergeArenaStatePayload(localRaw = {}, remoteRaw = {}) {
  const local = normalizeArenaStatePayload(localRaw);
  const remote = normalizeArenaStatePayload(remoteRaw);

  const deletedDrafts = mergeTombstoneMaps(local.deletedDrafts, remote.deletedDrafts);
  const deletedReviewDrafts = mergeTombstoneMaps(local.deletedReviewDrafts, remote.deletedReviewDrafts);

  const history = mergeArenaHistory(local.history, remote.history);
  const mistakes = mergeArenaMistakes(local.mistakes, remote.mistakes);
  const drafts = mergeTimestampedMap(local.drafts, remote.drafts, deletedDrafts, 40);
  const reviewDrafts = mergeTimestampedMap(local.reviewDrafts, remote.reviewDrafts, deletedReviewDrafts, 40);

  const maxMs = Math.max(parseIsoMs(local.updatedAt), parseIsoMs(remote.updatedAt));
  return {
    schemaVersion: ARENA_STATE_SCHEMA_VERSION,
    updatedAt: maxMs > 0 ? new Date(maxMs).toISOString() : new Date().toISOString(),
    history,
    mistakes,
    drafts,
    reviewDrafts,
    deletedDrafts,
    deletedReviewDrafts,
  };
}

export function buildAttemptRecord({
  id,
  exam,
  relativePath = '',
  grade,
  responses = undefined,
  flaggedIds = undefined,
  eliminated = undefined,
  elapsedSeconds = 0,
  status = null,
  learningStatusSynced = false,
  date = null,
  timestamp = null,
  updatedAt = null,
}) {
  const nowIso = updatedAt || new Date().toISOString();
  const pendingCount = Number(grade?.pendingCount || 0);
  const resolvedStatus = status || (pendingCount > 0 ? 'partial_review' : 'graded');
  const record = {
    id: id || `att-${Date.now()}`,
    examId: exam?.id || '',
    examTitle: exam?.title || '未命名試卷',
    subject: exam?.subject || '其他',
    mode: exam?.mode || 'mock',
    relativePath: relativePath || '',
    date: date || getTodayISO(),
    timestamp: timestamp || nowIso,
    updatedAt: nowIso,
    earnedPoints: grade?.earnedPoints ?? 0,
    maxPoints: grade?.maxPoints ?? 0,
    percentage: grade?.percentage ?? 0,
    elapsedSeconds: elapsedSeconds || 0,
    correctCount: grade?.correctCount ?? 0,
    partialCount: grade?.partialCount ?? 0,
    wrongCount: grade?.wrongCount ?? 0,
    pendingCount,
    blindSpotCount: grade?.blindSpotQuestions?.length ?? 0,
    confidentCorrect: grade?.confidenceStats?.confidentCorrect ?? 0,
    guessedCorrect: grade?.confidenceStats?.guessedCorrect ?? 0,
    forgotCount: grade?.confidenceStats?.forgotCount ?? 0,
    status: resolvedStatus, // 'partial_review' | 'graded'
    learningStatusSynced: Boolean(learningStatusSynced),
  };

  if (responses !== undefined && responses !== null) {
    const cleanResp = sanitizeAttemptResponses(responses);
    const cleanFlagged = Array.isArray(flaggedIds) ? [...new Set(flaggedIds)] : [];
    const cleanElim = sanitizeEliminatedMap(eliminated);
    record.responses = cleanResp;
    if (cleanFlagged.length > 0) record.flaggedIds = cleanFlagged;
    if (Object.keys(cleanElim).length > 0) record.eliminated = cleanElim;
    const summaries = buildQuestionSummaries(exam, cleanResp, grade, cleanFlagged);
    if (summaries.length > 0) record.questionSummaries = summaries;
  }

  if (exam && Array.isArray(exam.questions) && exam.questions.length > 0 && isSyntheticExam(exam, relativePath)) {
    record.examSnapshot = exam;
  }

  return record;
}

function mistakeToReconstructedResponse(m) {
  const q = m?.question || {};
  const reasons = Array.isArray(m?.reasons) ? m.reasons : [];
  let confidence = null;
  if (reasons.includes('忘記公式/定義')) confidence = 'forgot';
  else if (reasons.includes('靠猜')) confidence = 'guessed';

  let selfGrade = null;
  if (q.type !== 'mcq') {
    if (reasons.includes('答錯')) selfGrade = 'wrong';
    else if (reasons.includes('部分對')) selfGrade = 'partial';
    else selfGrade = 'correct';
  }

  return {
    answer: m?.lastUserAnswer ?? '',
    confidence,
    selfGrade,
    _reconstructedFromMistake: true,
    _mistakeReasons: reasons,
  };
}

export function computeChapterBreakdown(exam, responses = {}, unrecordedQuestionIds = []) {
  const questions = Array.isArray(exam?.questions) ? exam.questions : [];
  if (questions.length === 0) return [];
  const unrecordedSet = new Set(unrecordedQuestionIds || []);
  const byChapter = new Map();

  for (const q of questions) {
    const chapter = String(q.chapter || '未分類').trim() || '未分類';
    if (!byChapter.has(chapter)) {
      byChapter.set(chapter, {
        chapter,
        total: 0,
        correct: 0,
        partial: 0,
        wrong: 0,
        pending: 0,
        unrecorded: 0,
        blindSpots: 0,
        earnedPoints: 0,
        maxPoints: 0,
      });
    }
    const bucket = byChapter.get(chapter);
    const pts = Number(q.points || 0);
    bucket.total += 1;
    bucket.maxPoints += pts;

    if (unrecordedSet.has(q.id)) {
      bucket.unrecorded += 1;
      continue;
    }

    const resp = responses?.[q.id] || {};
    const g = gradeQuestionItem(q, resp);
    bucket.earnedPoints += g.earnedPoints;
    if (g.status === 'correct') bucket.correct += 1;
    else if (g.status === 'partial') bucket.partial += 1;
    else if (g.status === 'wrong') bucket.wrong += 1;
    else bucket.pending += 1;
    if (g.isBlindSpot) bucket.blindSpots += 1;
  }

  return Array.from(byChapter.values()).map((b) => {
    const gradedTotal = b.total - b.pending - b.unrecorded;
    const accuracyPct = gradedTotal > 0 ? Math.round((b.correct / gradedTotal) * 100) : null;
    return {
      ...b,
      earnedPoints: Math.round(b.earnedPoints * 10) / 10,
      accuracyPct,
    };
  });
}

function findMatchingMistakesForAttempt(attempt, mistakeBank = []) {
  if (!attempt || !Array.isArray(mistakeBank) || mistakeBank.length === 0) return [];
  const byAttemptId = mistakeBank.filter(
    (m) => Array.isArray(m?.recordedAttemptIds) && m.recordedAttemptIds.includes(attempt.id)
  );
  if (byAttemptId.length > 0) return byAttemptId;

  const sameTitleAndDate = mistakeBank.filter(
    (m) =>
      m?.examTitle &&
      attempt.examTitle &&
      m.examTitle === attempt.examTitle &&
      (!attempt.subject || m.subject === attempt.subject) &&
      attempt.date &&
      m.lastMissedAt === attempt.date
  );
  if (sameTitleAndDate.length > 0) return sameTitleAndDate;

  return mistakeBank.filter(
    (m) =>
      m?.examTitle &&
      attempt.examTitle &&
      m.examTitle === attempt.examTitle &&
      (!attempt.subject || m.subject === attempt.subject)
  );
}

/**
 * Resolves the richest available per-question detail payload for any history attempt:
 * - New attempts: full exam (from snapshot or workspace .exam.json) + exact saved responses
 * - Active partial_review attempts: merges latest reviewDrafts[attempt.id]
 * - Legacy attempts (before responses persistence): reconstructs from workspace .exam.json + mistakeBank
 */
export function resolveAttemptDetail({
  attempt,
  exams = [],
  reviewDraftsMap = {},
  mistakeBank = [],
} = {}) {
  if (!attempt) return null;

  const reviewDraft = reviewDraftsMap?.[attempt.id] || null;
  const matchedExamEntry =
    (attempt.relativePath && exams.find((e) => e.relativePath === attempt.relativePath)) ||
    (attempt.examId && exams.find((e) => e.data?.id === attempt.examId)) ||
    (attempt.examTitle &&
      exams.find(
        (e) =>
          e.data?.title === attempt.examTitle &&
          (!attempt.subject || e.data?.subject === attempt.subject)
      )) ||
    null;

  const matchedMistakes = findMatchingMistakesForAttempt(attempt, mistakeBank);
  const fullExam =
    (reviewDraft?.examSnapshot?.questions?.length ? reviewDraft.examSnapshot : null) ||
    (attempt.examSnapshot?.questions?.length ? attempt.examSnapshot : null) ||
    (matchedExamEntry?.data?.questions?.length ? matchedExamEntry.data : null) ||
    null;

  const resolvedRelativePath =
    attempt.relativePath || reviewDraft?.relativePath || matchedExamEntry?.relativePath || '';

  const totalFromAttemptCounts =
    Number(attempt.correctCount || 0) +
    Number(attempt.partialCount || 0) +
    Number(attempt.wrongCount || 0) +
    Number(attempt.pendingCount || 0);

  const hasSavedResponses =
    (attempt.responses !== undefined && attempt.responses !== null) ||
    (reviewDraft?.responses !== undefined && reviewDraft?.responses !== null) ||
    (Array.isArray(attempt.questionSummaries) && attempt.questionSummaries.length > 0);

  if (hasSavedResponses) {
    let responses = {};
    const preferReviewDraft =
      Boolean(reviewDraft?.responses) &&
      (attempt.responses === undefined ||
        parseIsoMs(reviewDraft.savedAt) >= parseIsoMs(attempt.updatedAt));

    if (preferReviewDraft) {
      responses = reviewDraft.responses || {};
    } else if (attempt.responses !== undefined && attempt.responses !== null) {
      responses = attempt.responses;
    } else if (Array.isArray(attempt.questionSummaries)) {
      for (const s of attempt.questionSummaries) {
        responses[s.id] = {
          answer: s.userAnswer || '',
          confidence: s.confidence || null,
          selfGrade: s.selfGrade || null,
          scratchpad: s.scratchpad || '',
        };
      }
    }

    const flaggedIds = Array.isArray(reviewDraft?.flaggedIds) && preferReviewDraft
      ? reviewDraft.flaggedIds
      : Array.isArray(attempt.flaggedIds)
        ? attempt.flaggedIds
        : Array.isArray(attempt.questionSummaries)
          ? attempt.questionSummaries.filter((s) => s.flagged).map((s) => s.id)
          : [];

    const eliminated =
      (preferReviewDraft && reviewDraft?.eliminated) || attempt.eliminated || {};

    if (fullExam) {
      return {
        exam: fullExam,
        relativePath: resolvedRelativePath,
        responses,
        flaggedIds,
        eliminated,
        detailLevel: 'full',
        hasFullExam: true,
        unrecordedQuestionIds: [],
        recoveredMistakeCount: 0,
        totalExpectedQuestions: fullExam.questions?.length || totalFromAttemptCounts,
        chapterBreakdown: computeChapterBreakdown(fullExam, responses, []),
      };
    }

    // Fallback: exam file missing, rebuild from saved questionSummaries + mistakeBank enrichment
    if (Array.isArray(attempt.questionSummaries) && attempt.questionSummaries.length > 0) {
      const mistakeByQId = new Map(
        matchedMistakes.filter((m) => m?.question?.id).map((m) => [m.question.id, m])
      );
      const passagesMap = new Map();
      const questions = attempt.questionSummaries.map((s, idx) => {
        const m = mistakeByQId.get(s.id);
        if (m?.passage?.id) passagesMap.set(m.passage.id, m.passage);
        if (m?.question) return { ...m.question, number: s.number ?? m.question.number ?? idx + 1 };
        return {
          id: s.id,
          number: s.number ?? idx + 1,
          type: s.type || 'fill',
          points: Number(s.points || 0),
          chapter: s.chapter || '',
          subtopic: s.subtopic || '',
          prompt: s.subtopic ? `（原試卷檔未載入）${s.subtopic}` : `（原試卷檔未載入）第 ${s.number ?? idx + 1} 題`,
          options: [],
          answer: s.answer ?? '',
          solution: '原試卷檔案未在目前裝置載入，僅顯示已保存之作答與批改摘要。',
        };
      });
      const fallbackExam = {
        id: attempt.examId || attempt.id,
        title: attempt.examTitle || '未命名試卷',
        subject: attempt.subject || '其他',
        mode: attempt.mode || 'mock',
        totalPoints: attempt.maxPoints || 100,
        passages: Array.from(passagesMap.values()),
        questions,
      };
      return {
        exam: fallbackExam,
        relativePath: resolvedRelativePath,
        responses,
        flaggedIds,
        eliminated,
        detailLevel: 'question_summaries',
        hasFullExam: false,
        unrecordedQuestionIds: [],
        recoveredMistakeCount: matchedMistakes.length,
        totalExpectedQuestions: questions.length,
        chapterBreakdown: computeChapterBreakdown(fallbackExam, responses, []),
      };
    }
  }

  // Legacy attempt (pre-v2.1): reconstruct what we can honestly from fullExam + mistakeBank
  const mistakeByQId = new Map(
    matchedMistakes.filter((m) => m?.question?.id).map((m) => [m.question.id, m])
  );

  if (fullExam) {
    const responses = {};
    const unrecordedQuestionIds = [];
    for (const q of fullExam.questions || []) {
      const m = mistakeByQId.get(q.id);
      if (m) {
        responses[q.id] = mistakeToReconstructedResponse(m);
      } else {
        unrecordedQuestionIds.push(q.id);
      }
    }
    return {
      exam: fullExam,
      relativePath: resolvedRelativePath,
      responses,
      flaggedIds: [],
      eliminated: {},
      detailLevel: 'legacy_reconstructed_full',
      hasFullExam: true,
      unrecordedQuestionIds,
      recoveredMistakeCount: matchedMistakes.length,
      totalExpectedQuestions: fullExam.questions?.length || totalFromAttemptCounts,
      chapterBreakdown: computeChapterBreakdown(fullExam, responses, unrecordedQuestionIds),
    };
  }

  if (matchedMistakes.length > 0) {
    const passagesMap = new Map();
    const responses = {};
    const sortedMistakes = [...matchedMistakes].sort(
      (a, b) => Number(a?.question?.number || 0) - Number(b?.question?.number || 0)
    );
    const questions = sortedMistakes
      .map((m, idx) => {
        if (!m?.question) return null;
        if (m.passage?.id) passagesMap.set(m.passage.id, m.passage);
        const q = { ...m.question, number: m.question.number ?? idx + 1 };
        responses[q.id] = mistakeToReconstructedResponse(m);
        return q;
      })
      .filter(Boolean);

    const reconstructedExam = {
      id: attempt.examId || attempt.id,
      title: attempt.examTitle || '未命名試卷',
      subject: attempt.subject || '其他',
      mode: attempt.mode || 'mock',
      totalPoints: attempt.maxPoints || 100,
      passages: Array.from(passagesMap.values()),
      questions,
    };

    return {
      exam: reconstructedExam,
      relativePath: resolvedRelativePath,
      responses,
      flaggedIds: [],
      eliminated: {},
      detailLevel: 'legacy_reconstructed_mistakes',
      hasFullExam: false,
      unrecordedQuestionIds: [],
      recoveredMistakeCount: questions.length,
      totalExpectedQuestions: Math.max(totalFromAttemptCounts, questions.length),
      chapterBreakdown: computeChapterBreakdown(reconstructedExam, responses, []),
    };
  }

  return {
    exam: null,
    relativePath: resolvedRelativePath,
    responses: {},
    flaggedIds: [],
    eliminated: {},
    detailLevel: 'summary_only',
    hasFullExam: false,
    unrecordedQuestionIds: [],
    recoveredMistakeCount: 0,
    totalExpectedQuestions: totalFromAttemptCounts,
    chapterBreakdown: [],
  };
}

export function computeMistakesFromGrade({
  exam,
  responses = {},
  grade,
  attemptId,
  existingMistakes = [],
  today = getTodayISO(),
}) {
  const nowIso = new Date().toISOString();
  const mistakeMap = new Map((existingMistakes || []).map((m) => [m.key, m]));

  for (const q of exam?.questions || []) {
    const g = grade?.perQuestion?.[q.id];
    if (!g || g.status === 'pending') continue; // Wait until self-graded before treating as mistake/resolved
    const resp = responses[q.id] || {};
    const key = `${exam?.subject || '其他'}::${q.chapter || ''}::${q.id}`;

    if (g.isBlindSpot) {
      const existing = mistakeMap.get(key);
      const prevIds = Array.isArray(existing?.recordedAttemptIds) ? existing.recordedAttemptIds : [];
      const alreadyCounted = Boolean(attemptId && prevIds.includes(attemptId));
      const nextIds = attemptId && !alreadyCounted ? [...prevIds, attemptId].slice(-50) : prevIds;

      const reasons = [];
      if (g.status === 'wrong') reasons.push('答錯');
      if (g.status === 'partial') reasons.push('部分對');
      if (resp.confidence === 'guessed') reasons.push('靠猜');
      if (resp.confidence === 'forgot') reasons.push('忘記公式/定義');
      if (reasons.length === 0) reasons.push('待檢核');

      mistakeMap.set(key, {
        key,
        subject: exam?.subject || '其他',
        examTitle: exam?.title || '',
        chapter: q.chapter || '未分類',
        subtopic: q.subtopic || '',
        question: q,
        passage: q.passageId
          ? (exam?.passages || []).find((p) => p.id === q.passageId) || null
          : null,
        lastUserAnswer: resp.answer || '',
        reasons: [...new Set(reasons)],
        missCount: alreadyCounted ? (existing?.missCount || 1) : (existing?.missCount || 0) + 1,
        recordedAttemptIds: nextIds,
        lastMissedAt: today,
        updatedAt: nowIso,
        resolved: false,
      });
    } else if (g.status === 'correct' && resp.confidence === 'confident') {
      if (mistakeMap.has(key)) {
        mistakeMap.set(key, {
          ...mistakeMap.get(key),
          resolved: true,
          resolvedAt: today,
          updatedAt: nowIso,
        });
      }
    }
  }

  return Array.from(mistakeMap.values()).sort((a, b) =>
    String(b.lastMissedAt || '').localeCompare(String(a.lastMissedAt || ''))
  );
}
