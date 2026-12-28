import { useState, useEffect, useMemo, useRef, useCallback } from 'react';
import {
  ArrowLeft,
  ArrowRight,
  Lightbulb,
  AlertTriangle,
  Flame,
  Clock,
  Keyboard,
  Edit3,
  CheckCircle2,
  XCircle,
  Sparkles,
  Undo2,
  Eye,
  Shuffle,
  Check,
  X,
} from 'lucide-react';
import { renderMarkdownWithKatex } from '../utils/markdownRenderer';
import { SUBJECT_CONFIG, getTodayISO } from '../utils/examArenaUtils';
import {
  FLASHCARD_RATING_OPTIONS,
  FLASHCARD_STATUS_META,
  previewSm2Schedule,
  isCardLeech,
  isMistakeCard,
} from '../utils/flashcardUtils';
import { hasOpenModal } from '../hooks/useModalA11y';

function CardMarkdown({ content, className = '' }) {
  const html = useMemo(() => renderMarkdownWithKatex(content || ''), [content]);
  return (
    <div
      className={`fc-markdown markdown-body ${className}`}
      dangerouslySetInnerHTML={{ __html: html }}
    />
  );
}

const MODE_META = {
  due: { label: '今日到期快答', tone: 'primary' },
  mistakes: { label: '錯題快答特訓', tone: 'danger' },
  quiz: { label: '選擇題直測', tone: 'primary' },
  cram: { label: '考前自由刷', tone: 'purple' },
  leech: { label: '頑固卡特訓', tone: 'danger' },
  new: { label: '新卡預習', tone: 'blue' },
  single: { label: '單卡強化', tone: 'amber' },
};

export default function FlashcardStudySession({
  initialCards = [],
  allCardsById,
  mode = 'due',
  subjectLabel = '全部科目',
  isCramMode = false,
  dailyGoal = 20,
  reviewedToday = 0,
  streakDays = 0,
  onRateCard,
  onUndoReview,
  onEditCard,
  onExit,
  onRestartCram,
}) {
  const [queueIds, setQueueIds] = useState(() => initialCards.map((c) => c.id));
  const [cursor, setCursor] = useState(0);

  // Inline reveal state (NO 3D card flip!)
  const [isRevealed, setIsRevealed] = useState(false);
  const [selectedOptionKey, setSelectedOptionKey] = useState(null);
  const [pendingRating, setPendingRating] = useState(null);
  const [showFineRatings, setShowFineRatings] = useState(false);
  const [showHint, setShowHint] = useState(false);
  const [showShortcuts, setShowShortcuts] = useState(false);
  const [requeuedCount, setRequeuedCount] = useState(0);

  // Calm elapsed timer (no nagging 3s panic warning)
  const [elapsedMs, setElapsedMs] = useState(0);
  const cardShownAtRef = useRef(0);
  const answerLatencyMsRef = useRef(null);

  // Session analytics & undo stack
  const [sessionStats, setSessionStats] = useState({
    reviewed: 0,
    again: 0,
    hard: 0,
    good: 0,
    easy: 0,
    totalResponseMs: 0,
  });
  const [undoStack, setUndoStack] = useState([]);

  const todayISO = getTodayISO();
  const currentCardId = queueIds[cursor] || null;
  const currentCard = currentCardId ? allCardsById.get(currentCardId) || null : null;
  const isComplete = cursor >= queueIds.length || !currentCard;

  const hasMcqQuiz = Boolean(
    currentCard?.quiz?.options?.length >= 2 && currentCard?.quiz?.answerKey
  );
  const isMcqCorrect = hasMcqQuiz && selectedOptionKey
    ? selectedOptionKey === currentCard.quiz.answerKey
    : null;

  useEffect(() => {
    if (isComplete || isRevealed) return undefined;
    cardShownAtRef.current = Date.now();
    answerLatencyMsRef.current = null;

    const timer = window.setInterval(() => {
      if (answerLatencyMsRef.current === null) {
        setElapsedMs(Date.now() - cardShownAtRef.current);
      }
    }, 100);
    return () => window.clearInterval(timer);
  }, [cursor, currentCardId, isComplete, isRevealed]);

  const ratingPreviews = useMemo(() => {
    if (!currentCard) return {};
    const out = {};
    for (const opt of FLASHCARD_RATING_OPTIONS) {
      out[opt.rating] = previewSm2Schedule(currentCard, opt.rating, todayISO);
    }
    return out;
  }, [currentCard, todayISO]);

  const handleRevealInline = useCallback(() => {
    if (isRevealed) return;
    const dt = Date.now() - cardShownAtRef.current;
    answerLatencyMsRef.current = dt;
    setElapsedMs(dt);
    setIsRevealed(true);
  }, [isRevealed]);

  const handleSelectQuizOption = useCallback(
    (optionKey) => {
      if (!hasMcqQuiz || isRevealed) return;
      const dt = Date.now() - cardShownAtRef.current;
      answerLatencyMsRef.current = dt;
      setElapsedMs(dt);
      const normKey = String(optionKey || '').toUpperCase();
      setSelectedOptionKey(normKey);
      const correct = normKey === currentCard.quiz.answerKey;
      // Auto-map objective result to SM-2 rating (can be overridden before continuing)
      setPendingRating(correct ? 3 : 1);
      setIsRevealed(true);
    },
    [hasMcqQuiz, isRevealed, currentCard]
  );

  const handleCommitRating = useCallback(
    (rating) => {
      if (!currentCard || isComplete) return;
      const responseMs = answerLatencyMsRef.current ?? (Date.now() - cardShownAtRef.current);

      const snapshot = {
        cursor,
        queueIds: [...queueIds],
        requeuedCount,
        sessionStats: { ...sessionStats },
        cardId: currentCard.id,
        prevCard: currentCard,
        rating,
        selectedOptionKey,
        pendingRating,
      };
      setUndoStack((prev) => [...prev.slice(-19), snapshot]);

      onRateCard?.(currentCard.id, rating, { responseMs, isCramMode });

      const ratingKey = rating === 1 ? 'again' : rating === 2 ? 'hard' : rating === 3 ? 'good' : 'easy';
      setSessionStats((prev) => ({
        ...prev,
        reviewed: prev.reviewed + 1,
        [ratingKey]: (prev[ratingKey] || 0) + 1,
        totalResponseMs: prev.totalResponseMs + responseMs,
      }));

      if (rating === 1) {
        setQueueIds((prev) => {
          const next = [...prev];
          const insertAt = Math.min(next.length, cursor + 3);
          next.splice(insertAt, 0, currentCard.id);
          return next;
        });
        setRequeuedCount((n) => n + 1);
      }

      setIsRevealed(false);
      setSelectedOptionKey(null);
      setPendingRating(null);
      setShowFineRatings(false);
      setElapsedMs(0);
      setShowHint(false);
      setCursor((c) => c + 1);
    },
    [
      currentCard,
      isComplete,
      cursor,
      queueIds,
      requeuedCount,
      sessionStats,
      selectedOptionKey,
      pendingRating,
      onRateCard,
      isCramMode,
    ]
  );

  const handleUndo = useCallback(() => {
    if (undoStack.length === 0) return;
    const last = undoStack[undoStack.length - 1];
    setUndoStack((prev) => prev.slice(0, -1));
    setQueueIds(last.queueIds);
    setCursor(last.cursor);
    setRequeuedCount(last.requeuedCount);
    setSessionStats(last.sessionStats);
    setElapsedMs(0);
    setShowHint(false);
    setSelectedOptionKey(last.selectedOptionKey || null);
    setPendingRating(last.pendingRating ?? null);
    setIsRevealed(true);
    onUndoReview?.(last.prevCard, last.rating);
  }, [undoStack, onUndoReview]);

  // Keyboard shortcuts
  useEffect(() => {
    const onKeyDown = (e) => {
      if (hasOpenModal()) return;
      const tag = String(e.target?.tagName || '').toLowerCase();
      if (tag === 'input' || tag === 'textarea' || tag === 'select' || e.target?.isContentEditable) return;
      if (e.ctrlKey || e.metaKey || e.altKey) return;

      if (e.key === 'Escape') {
        e.preventDefault();
        if (showShortcuts) setShowShortcuts(false);
        else onExit?.();
        return;
      }

      if (isComplete) return;

      const lower = e.key.toLowerCase();

      if (lower === 'z' && undoStack.length > 0) {
        e.preventDefault();
        handleUndo();
        return;
      }

      if (!isRevealed) {
        if (lower === 'h' && currentCard?.hint) {
          e.preventDefault();
          setShowHint((p) => !p);
          return;
        }
        if (hasMcqQuiz) {
          const idxByKey = { a: 0, b: 1, c: 2, d: 3, 1: 0, 2: 1, 3: 2, 4: 3 };
          if (lower in idxByKey) {
            const opt = currentCard.quiz.options[idxByKey[lower]];
            if (opt) {
              e.preventDefault();
              handleSelectQuizOption(opt.key);
              return;
            }
          }
        }
        if (e.key === ' ' || e.key === 'Enter') {
          e.preventDefault();
          handleRevealInline();
        }
        return;
      }

      // Revealed state
      if (hasMcqQuiz && (e.key === ' ' || e.key === 'Enter')) {
        e.preventDefault();
        handleCommitRating(pendingRating || (isMcqCorrect ? 3 : 1));
      } else if (['1', '2', '3', '4'].includes(e.key)) {
        e.preventDefault();
        handleCommitRating(Number(e.key));
      }
    };

    window.addEventListener('keydown', onKeyDown);
    return () => window.removeEventListener('keydown', onKeyDown);
  }, [
    isComplete,
    isRevealed,
    hasMcqQuiz,
    isMcqCorrect,
    pendingRating,
    currentCard,
    showShortcuts,
    undoStack.length,
    handleRevealInline,
    handleSelectQuizOption,
    handleCommitRating,
    handleUndo,
    onExit,
  ]);

  const elapsedSec = elapsedMs / 1000;
  const modeMeta = MODE_META[mode] || MODE_META.due;
  const totalSlots = Math.max(1, queueIds.length);
  const progressPct = Math.min(100, Math.round((Math.min(cursor, totalSlots) / totalSlots) * 100));

  // ================= SESSION COMPLETE VIEW =================
  if (isComplete) {
    const avgSec = sessionStats.reviewed > 0
      ? (sessionStats.totalResponseMs / sessionStats.reviewed / 1000).toFixed(1)
      : '0.0';
    const goalPct = Math.min(100, Math.round((reviewedToday / Math.max(1, dailyGoal)) * 100));

    return (
      <div className="fc-study-shell">
        <div className="fc-study-topbar">
          <button type="button" className="arena-btn-secondary" onClick={onExit}>
            <ArrowLeft size={15} /> 返回快答中樞
          </button>
          <span className={`fc-mode-pill tone-${modeMeta.tone}`}>{modeMeta.label}</span>
        </div>

        <div className="fc-complete-card">
          <div className="fc-complete-icon">
            <CheckCircle2 size={38} />
          </div>
          <h2>本輪錯題快答完成！</h2>
          <p>
            已完成 <strong>{sessionStats.reviewed}</strong> 題主動提取（平均耗時 {avgSec} 秒），
            {requeuedCount > 0 ? `完成 ${requeuedCount} 次本輪錯題回馬槍重練。` : '全數一次過關！'}
          </p>

          <div className="fc-complete-breakdown">
            <div className="fc-brk-pill tone-danger">
              <span>重練</span>
              <strong>{sessionStats.again}</strong>
            </div>
            <div className="fc-brk-pill tone-amber">
              <span>困難</span>
              <strong>{sessionStats.hard}</strong>
            </div>
            <div className="fc-brk-pill tone-primary">
              <span>記得</span>
              <strong>{sessionStats.good}</strong>
            </div>
            <div className="fc-brk-pill tone-emerald">
              <span>秒答</span>
              <strong>{sessionStats.easy}</strong>
            </div>
          </div>

          <div className="fc-complete-goal-box">
            <div className="fc-complete-goal-head">
              <span>今日目標進度：{reviewedToday} / {dailyGoal} 題</span>
              <strong>🔥 連續 {streakDays} 天</strong>
            </div>
            <div className="arena-meter-track">
              <div
                className="arena-meter-fill"
                style={{ width: `${goalPct}%`, background: 'var(--accent-emerald)' }}
              />
            </div>
          </div>

          <div className="fc-complete-actions">
            {onRestartCram && (
              <button type="button" className="arena-btn-secondary" onClick={onRestartCram}>
                <Shuffle size={15} /> 再刷一輪洗牌
              </button>
            )}
            <button type="button" className="arena-btn-primary" onClick={onExit}>
              <Sparkles size={15} /> 返回快答中樞
            </button>
          </div>
        </div>
      </div>
    );
  }

  const subjColor = SUBJECT_CONFIG[currentCard.subject]?.color || '#7c3aed';
  const statusMeta = FLASHCARD_STATUS_META[currentCard.srs?.status] || FLASHCARD_STATUS_META.new;
  const leech = isCardLeech(currentCard);
  const fromMistake = isMistakeCard(currentCard);

  return (
    <div className="fc-study-shell fc-drill-shell">
      {/* Top Progress Bar & Controls */}
      <div className="fc-study-topbar">
        <div className="fc-study-topbar-left">
          <button type="button" className="arena-btn-secondary" onClick={onExit}>
            <ArrowLeft size={15} /> 結束練習
          </button>
          <span className={`fc-mode-pill tone-${modeMeta.tone}`}>{modeMeta.label}</span>
          <span className="fc-study-subj-chip">{subjectLabel}</span>
        </div>

        <div className="fc-study-topbar-right">
          <span className="fc-study-counter">
            <strong>{cursor + 1}</strong> / {queueIds.length}
            {requeuedCount > 0 && <em className="fc-requeue-badge">含 {requeuedCount} 次重練</em>}
          </span>
          <button
            type="button"
            className="arena-btn-ghost"
            onClick={handleUndo}
            disabled={undoStack.length === 0}
            title="撤銷上一題 (Z)"
          >
            <Undo2 size={14} /> 撤銷
          </button>
          {onEditCard && (
            <button
              type="button"
              className="arena-btn-ghost"
              onClick={() => onEditCard(currentCard)}
              title="編輯此張卡片"
            >
              <Edit3 size={14} /> 編輯
            </button>
          )}
          <button
            type="button"
            className="arena-btn-ghost"
            onClick={() => setShowShortcuts((p) => !p)}
            title="鍵盤快捷鍵說明"
            aria-label="鍵盤快捷鍵說明"
          >
            <Keyboard size={14} />
          </button>
        </div>
      </div>

      {/* Slim Session Progress Track */}
      <div className="fc-study-progress-track">
        <div className="fc-study-progress-fill" style={{ width: `${progressPct}%` }} />
      </div>

      {showShortcuts && (
        <div className="fc-shortcuts-bar">
          <span><kbd>A/B/C/D</kbd> 或 <kbd>1-4</kbd> 選擇題直接作答</span>
          <span><kbd>Space</kbd> / <kbd>Enter</kbd> 展開解析或下一題</span>
          <span><kbd>1</kbd> 沒記熟 · <kbd>3</kbd> 記住了 · <kbd>H</kbd> 提示 · <kbd>Z</kbd> 撤銷</span>
          <button type="button" className="fc-icon-close" onClick={() => setShowShortcuts(false)} aria-label="關閉快捷鍵提示">
            <X size={13} />
          </button>
        </div>
      )}

      {/* Spacious Single-Stream Inline Drill Card (No 3D Flip!) */}
      <article className="fc-drill-card">
        <div className="fc-face-header">
          <div className="fc-face-badges">
            <span
              className="arena-subj-tag"
              style={{ background: `${subjColor}18`, color: subjColor }}
            >
              {currentCard.subject}
            </span>
            {currentCard.code && <span className="fc-code-chip">{currentCard.code}</span>}
            {currentCard.chapter && <span className="fc-chapter-chip">{currentCard.chapter}</span>}
            {hasMcqQuiz && <span className="fc-quiz-badge">選擇直測</span>}
            {fromMistake && !hasMcqQuiz && <span className="fc-mistake-origin-badge">錯題提煉</span>}
            <span className={`fc-status-pill tone-${statusMeta.tone}`}>{statusMeta.label}</span>
            {leech && (
              <span className="fc-leech-pill">
                <Flame size={11} /> 頑固 ({currentCard.srs.lapses} 次)
              </span>
            )}
          </div>

          <div className="fc-calm-timer" title="作答耗時紀錄">
            <Clock size={13} />
            <span>{elapsedSec.toFixed(1)}s</span>
          </div>
        </div>

        {/* Question Prompt — always visible on screen */}
        <div className="fc-drill-prompt">
          <div className="fc-side-eyebrow">
            {hasMcqQuiz ? 'MISTAKE QUICK QUIZ · 直接選答案' : 'ACTIVE RECALL · 先想答案再展開核對'}
          </div>
          <CardMarkdown content={currentCard.front} className="fc-prompt-md fc-drill-prompt-md" />

          {currentCard.hint && !isRevealed && (
            <div className="fc-hint-area">
              {showHint ? (
                <div className="fc-hint-box">
                  <Lightbulb size={14} />
                  <span>{currentCard.hint}</span>
                </div>
              ) : (
                <button
                  type="button"
                  className="fc-hint-btn"
                  onClick={() => setShowHint(true)}
                >
                  <Lightbulb size={13} /> 提示 (H)
                </button>
              )}
            </div>
          )}
        </div>

        {/* Interactive MCQ Options when card came from a multiple-choice mistake */}
        {hasMcqQuiz && (
          <div className="fc-quiz-options">
            {currentCard.quiz.options.map((opt) => {
              const isSelected = selectedOptionKey === opt.key;
              const isCorrectOption = opt.key === currentCard.quiz.answerKey;
              let stateCls = '';
              if (isRevealed) {
                if (isCorrectOption) stateCls = 'is-correct';
                else if (isSelected && !isCorrectOption) stateCls = 'is-wrong';
                else stateCls = 'is-muted';
              } else if (isSelected) {
                stateCls = 'is-selected';
              }

              return (
                <button
                  key={opt.key}
                  type="button"
                  className={`fc-quiz-opt ${stateCls}`}
                  disabled={isRevealed}
                  onClick={() => handleSelectQuizOption(opt.key)}
                >
                  <span className="fc-quiz-opt-key">{opt.key}</span>
                  <div className="fc-quiz-opt-body">
                    <CardMarkdown content={opt.text} className="is-inline" />
                  </div>
                  {isRevealed && isCorrectOption && (
                    <CheckCircle2 size={17} className="fc-quiz-opt-icon is-ok" />
                  )}
                  {isRevealed && isSelected && !isCorrectOption && (
                    <XCircle size={17} className="fc-quiz-opt-icon is-bad" />
                  )}
                </button>
              );
            })}
          </div>
        )}

        {/* Inline Revealed Explanation Panel (No face flip!) */}
        {isRevealed && (
          <div className="fc-drill-reveal-panel">
            {hasMcqQuiz && selectedOptionKey && (
              <div className={`fc-quiz-result-banner ${isMcqCorrect ? 'is-ok' : 'is-bad'}`}>
                {isMcqCorrect ? (
                  <>
                    <CheckCircle2 size={17} />
                    <span>答對了！正確答案是 <strong>({currentCard.quiz.answerKey})</strong></span>
                  </>
                ) : (
                  <>
                    <XCircle size={17} />
                    <span>
                      你選了 <strong>({selectedOptionKey})</strong>，正確答案是 <strong>({currentCard.quiz.answerKey})</strong> · 已排入本輪回馬槍
                    </span>
                  </>
                )}
              </div>
            )}

            <div className="fc-side-eyebrow is-answer">ANSWER & KEY TAKEAWAY · 核心解析</div>
            <CardMarkdown content={currentCard.back} className="fc-answer-md" />

            {currentCard.mnemonic && (
              <div className="fc-callout is-mnemonic">
                <Lightbulb size={15} style={{ flexShrink: 0, marginTop: 2 }} />
                <div>
                  <div className="fc-callout-title">速記口訣 / 易混對照</div>
                  <CardMarkdown content={currentCard.mnemonic} />
                </div>
              </div>
            )}

            {currentCard.pitfall && (
              <div className="fc-callout is-pitfall">
                <AlertTriangle size={15} style={{ flexShrink: 0, marginTop: 2 }} />
                <div>
                  <div className="fc-callout-title">考場防錯陷阱</div>
                  <CardMarkdown content={currentCard.pitfall} />
                </div>
              </div>
            )}

            {currentCard.tags && currentCard.tags.length > 0 && (
              <div className="fc-card-tags-row">
                {currentCard.tags.map((t) => (
                  <span key={t} className="fc-tag-chip">#{t}</span>
                ))}
              </div>
            )}
          </div>
        )}
      </article>

      {/* Bottom Action Area */}
      <div className="fc-study-controls">
        {!isRevealed ? (
          <button
            type="button"
            className="fc-reveal-big-btn"
            onClick={handleRevealInline}
          >
            <Eye size={17} />
            {hasMcqQuiz ? '跳過作答，直接看解析' : '顯示答案與口訣'}
            <kbd>Space</kbd>
          </button>
        ) : hasMcqQuiz && selectedOptionKey ? (
          <div className="fc-quiz-next-wrap">
            <button
              type="button"
              className="fc-reveal-big-btn"
              onClick={() => handleCommitRating(pendingRating || (isMcqCorrect ? 3 : 1))}
            >
              {isMcqCorrect ? <Check size={17} /> : <ArrowRight size={17} />}
              {isMcqCorrect
                ? `記住了 · 下一題（${ratingPreviews[pendingRating || 3]?.label || ''}）`
                : '知道了 · 排入本輪重練並下一題'}
              <kbd>Space</kbd>
            </button>

            <div className="fc-fine-rating-row">
              <span>{isMcqCorrect ? '其實是靠猜？改排程：' : '手動覆寫本次排程：'}</span>
              {FLASHCARD_RATING_OPTIONS.map((opt) => (
                <button
                  key={opt.id}
                  type="button"
                  className={`fc-fine-chip tone-${opt.tone}`}
                  onClick={() => handleCommitRating(opt.rating)}
                >
                  <kbd>{opt.key}</kbd> {opt.label} ({ratingPreviews[opt.rating]?.label})
                </button>
              ))}
            </div>
          </div>
        ) : (
          <div className="fc-binary-controls-wrap">
            <div className="fc-binary-rating-grid">
              <button
                type="button"
                className="fc-binary-btn is-again"
                onClick={() => handleCommitRating(1)}
              >
                <div className="fc-rate-top">
                  <kbd>1</kbd>
                  <strong>沒記熟 · 再練</strong>
                </div>
                <span className="fc-rate-interval">{ratingPreviews[1]?.label || '本輪重練'}</span>
              </button>
              <button
                type="button"
                className="fc-binary-btn is-good"
                onClick={() => handleCommitRating(3)}
              >
                <div className="fc-rate-top">
                  <kbd>3</kbd>
                  <strong>記住了 · 過關</strong>
                </div>
                <span className="fc-rate-interval">{ratingPreviews[3]?.label || '拉長間隔'}</span>
              </button>
            </div>

            <div className="fc-fine-rating-row">
              {showFineRatings ? (
                <>
                  <span>微調間隔：</span>
                  <button
                    type="button"
                    className="fc-fine-chip tone-amber"
                    onClick={() => handleCommitRating(2)}
                  >
                    <kbd>2</kbd> 困難 ({ratingPreviews[2]?.label})
                  </button>
                  <button
                    type="button"
                    className="fc-fine-chip tone-emerald"
                    onClick={() => handleCommitRating(4)}
                  >
                    <kbd>4</kbd> 秒答 ({ratingPreviews[4]?.label})
                  </button>
                </>
              ) : (
                <button
                  type="button"
                  className="link-btn"
                  onClick={() => setShowFineRatings(true)}
                >
                  展開細分間隔（2 困難 / 4 秒答）
                </button>
              )}
            </div>
          </div>
        )}
      </div>
    </div>
  );
}
