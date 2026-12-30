import { memo, Suspense, lazy, useState, useEffect, useMemo, useCallback, useRef } from 'react';
import {
  Crosshair,
  BookOpen,
  Clock,
  Play,
  Pause,
  CheckCircle2,
  XCircle,
  AlertTriangle,
  RotateCcw,
  RefreshCw,
  Brain,
  Flame,
  FileText,
  ChevronLeft,
  ChevronRight,
  Save,
  Sparkles,
  Upload,
  Filter,
  ShieldAlert,
  Award,
  Check,
  HelpCircle,
  Zap,
  History,
  Flag,
  Maximize2,
  Minimize2,
  Keyboard,
  PenTool,
  Eye,
  EyeOff,
  ChevronDown,
  ChevronUp,
  Target,
  Lightbulb,
  Pin,
  X,
  ArrowRight,
  Wand2,
  GitBranch,
  BarChart3,
} from 'lucide-react';
import { useModalA11y } from '../hooks/useModalA11y';
import ViewSkeleton from './ViewSkeleton';
import { renderMarkdownWithKatex } from '../utils/markdownRenderer';

const ExamGeneratorModal = lazy(() => import('./ExamGeneratorModal'));
const QuestionBankMindmap = lazy(() => import('./QuestionBankMindmap'));
const FlashcardHub = lazy(() => import('./FlashcardHub'));
import {
  getAssetManifest,
  fetchCloudAssetText,
  uploadTextAssetToCloud,
} from '../services/cloudAssetService';
import { pushCloudDoc, SYNC_KEYS } from '../services/cloudSyncService';
import { getCloudAuthState } from '../services/supabaseClient';
import {
  ARENA_PATHS,
  SUBJECT_CONFIG,
  CONFIDENCE_OPTIONS,
  MODE_LABELS,
  getTodayISO,
  formatSeconds,
  suggestFillSelfGrade,
  gradeExamSession,
  computeWeightedProjection,
  parseConsolidatedLearningStatus,
  computeChapterUpdatesFromGrade,
  updateLearningStatusMarkdown,
  createEmptyArenaState,
  mergeArenaHistory,
  buildAttemptRecord,
  computeMistakesFromGrade,
  resolveAttemptDetail,
  computeChapterBreakdown,
} from '../utils/examArenaUtils';
import {
  computeFlashcardStats,
  createCardFromExamQuestion,
  createCardFromMistake,
  addCardsWithDedup,
  isCardLeech,
} from '../utils/flashcardUtils';

const MATH_SNIPPETS = [
  { label: '分數', insert: '\\frac{}{}', cursorBack: 3, title: '插入分數 \\frac{a}{b}' },
  { label: '根號', insert: '\\sqrt{}', cursorBack: 1, title: '插入根號 \\sqrt{x}' },
  { label: 'π', insert: '\\pi', cursorBack: 0, title: '插入 \\pi' },
  { label: '∞', insert: '\\infty', cursorBack: 0, title: '插入 \\infty' },
  { label: 'eˣ', insert: 'e^{}', cursorBack: 1, title: '插入指數 e^{x}' },
  { label: 'ln', insert: '\\ln()', cursorBack: 1, title: '插入自然對數 \\ln()' },
  { label: '±', insert: '\\pm ', cursorBack: 0, title: '插入正負號 \\pm' },
  { label: '≤', insert: '\\le ', cursorBack: 0, title: '插入小於等於 \\le' },
  { label: '≥', insert: '\\ge ', cursorBack: 0, title: '插入大於等於 \\ge' },
  { label: '∫', insert: '\\int_{}^{}', cursorBack: 4, title: '插入定積分 \\int_{a}^{b}' },
  { label: 'Σ', insert: '\\sum_{n=1}^{\\infty}', cursorBack: 0, title: '插入無窮級數' },
  { label: '[a,b)', insert: '[, )', cursorBack: 3, title: '插入半開閉區間' },
];

function formatAnswerForMathPreview(raw) {
  const s = String(raw || '').trim();
  if (!s) return '';
  if (s.includes('$')) return s;
  if (/[\\^_]/.test(s)) return `$${s}$`;
  return s;
}

function formatAttemptTime(timestamp) {
  if (!timestamp) return '';
  const d = new Date(timestamp);
  if (Number.isNaN(d.getTime())) return '';
  return `${String(d.getHours()).padStart(2, '0')}:${String(d.getMinutes()).padStart(2, '0')}`;
}

const MarkdownBlock = memo(function MarkdownBlock({ content, className = '' }) {
  const markup = useMemo(() => ({ __html: renderMarkdownWithKatex(content || '') }), [content]);
  return (
    <div
      className={`arena-markdown markdown-body ${className}`}
      dangerouslySetInnerHTML={markup}
    />
  );
});

const ExamArena = memo(function ExamArena({
  onPreviewFile,
  showToast,
  assetManifestVersion = 0,
  courses = [],
  onOpenAiSettings,
  onRequireUnlock,
  flashcardsStore = null,
  onUpdateFlashcards,
  onResyncFlashcardsFromMd,
  arenaState = null,
  onUpdateArenaState,
  launchTarget = null,
  onConsumeLaunchTarget,
  onSessionActiveChange,
}) {
  const isElectron = Boolean(window.electronAPI?.isElectron);

  const [subTab, setSubTab] = useState('library'); // 'library' | 'flashcards' | 'mistakes' | 'decay' | 'history'
  const [pendingFlashcardAction, setPendingFlashcardAction] = useState(null);
  const [isFlashcardStudying, setIsFlashcardStudying] = useState(false);
  const [subjectFilter, setSubjectFilter] = useState('ALL');
  const [exams, setExams] = useState([]);
  const [isLoadingExams, setIsLoadingExams] = useState(false);
  const [examLoadError, setExamLoadError] = useState('');
  const [questionBanks, setQuestionBanks] = useState({
    微積分: null,
    計算機概論: null,
    英文: null,
  });
  const [isLoadingBanks, setIsLoadingBanks] = useState(false);

  const safeArenaState = useMemo(
    () => arenaState || createEmptyArenaState(),
    [arenaState]
  );
  const history = useMemo(() => safeArenaState.history || [], [safeArenaState.history]);
  const mistakeBank = useMemo(() => safeArenaState.mistakes || [], [safeArenaState.mistakes]);
  const draftsMap = useMemo(() => safeArenaState.drafts || {}, [safeArenaState.drafts]);
  const reviewDraftsMap = useMemo(() => safeArenaState.reviewDrafts || {}, [safeArenaState.reviewDrafts]);
  const reviewDraftsList = useMemo(
    () =>
      Object.values(reviewDraftsMap).sort((a, b) =>
        String(b?.savedAt || '').localeCompare(String(a?.savedAt || ''))
      ),
    [reviewDraftsMap]
  );
  const draftsList = useMemo(
    () =>
      Object.values(draftsMap).sort((a, b) =>
        String(b?.savedAt || '').localeCompare(String(a?.savedAt || ''))
      ),
    [draftsMap]
  );

  const [decayRows, setDecayRows] = useState([]);
  const [decayLoadError, setDecayLoadError] = useState('');

  // AI Exam Generator Modal
  const [isGenModalOpen, setIsGenModalOpen] = useState(false);

  // Active exam session state
  const [activeSession, setActiveSession] = useState(null);
  const [isSyncingResults, setIsSyncingResults] = useState(false);

  // Answering UI enhancements
  const [focusMode, setFocusMode] = useState(false);
  const [fontScale, setFontScale] = useState('md'); // 'sm' | 'md' | 'lg'
  const [navFilter, setNavFilter] = useState('all'); // 'all' | 'unanswered' | 'flagged' | 'untagged'
  const [mobileNavOpen, setMobileNavOpen] = useState(false);
  const [showShortcuts, setShowShortcuts] = useState(false);
  const [scratchpadOpen, setScratchpadOpen] = useState(false);
  const [confirmModal, setConfirmModal] = useState(null); // null | 'exit' | 'submit' | 'retake'
  const [pendingDiscardReviewId, setPendingDiscardReviewId] = useState(null);
  const [pendingDiscardDraftId, setPendingDiscardDraftId] = useState(null);

  const activeSessionRef = useRef(activeSession);
  useEffect(() => {
    activeSessionRef.current = activeSession;
  }, [activeSession]);

  const { dialogRef: confirmModalRef } = useModalA11y({
    isOpen: Boolean(confirmModal),
    onClose: () => setConfirmModal(null),
  });

  // Notify App shell when an exam/review/flashcard session is active so tab switches preserve live state
  useEffect(() => {
    onSessionActiveChange?.(Boolean(activeSession || isFlashcardStudying));
    return () => {
      onSessionActiveChange?.(false);
    };
  }, [activeSession, isFlashcardStudying, onSessionActiveChange]);

  // Helper: persist a review draft + matching history row (cross-platform!)
  const saveReviewSnapshot = useCallback(
    async (session, { immediateCloud = false, promptUnlock = false, clearDraft = false } = {}) => {
      if (!session || session.phase !== 'reviewing' || !session.exam || !onUpdateArenaState) return null;
      const attemptId = session.attemptId || `att-${Date.now()}`;
      const exam = session.exam;
      const responses = session.responses || {};
      const elapsedSeconds = session.elapsedSeconds || 0;
      const grade = gradeExamSession(exam, responses);
      const nowIso = new Date().toISOString();
      const today = getTodayISO();

      return onUpdateArenaState(
        (prev) => {
          const base = prev || createEmptyArenaState();
          const existingAttempt = (base.history || []).find((h) => h.id === attemptId);
          const attemptRecord = buildAttemptRecord({
            id: attemptId,
            exam,
            relativePath: session.relativePath || '',
            grade,
            responses,
            flaggedIds: session.flaggedIds || [],
            eliminated: session.eliminated || {},
            elapsedSeconds,
            learningStatusSynced: Boolean(existingAttempt?.learningStatusSynced || session.synced),
            date: existingAttempt?.date || today,
            timestamp: existingAttempt?.timestamp || nowIso,
            updatedAt: nowIso,
          });
          const nextHistory = mergeArenaHistory([attemptRecord], base.history || []);
          const nextMistakes = computeMistakesFromGrade({
            exam,
            responses,
            grade,
            attemptId,
            existingMistakes: base.mistakes || [],
            today,
          });

          const nextDrafts = { ...(base.drafts || {}) };
          const nextDeletedDrafts = { ...(base.deletedDrafts || {}) };
          if (clearDraft && exam.id && nextDrafts[exam.id]) {
            delete nextDrafts[exam.id];
            nextDeletedDrafts[exam.id] = nowIso;
          }

          const nextReviewDrafts = { ...(base.reviewDrafts || {}) };
          const nextDeletedReviewDrafts = { ...(base.deletedReviewDrafts || {}) };
          if (session.synced && grade.pendingCount === 0) {
            delete nextReviewDrafts[attemptId];
            nextDeletedReviewDrafts[attemptId] = nowIso;
          } else {
            nextReviewDrafts[attemptId] = {
              attemptId,
              examId: exam.id || '',
              examTitle: exam.title || '未命名試卷',
              subject: exam.subject || '其他',
              relativePath: session.relativePath || '',
              examSnapshot: exam,
              responses,
              flaggedIds: session.flaggedIds || [],
              eliminated: session.eliminated || {},
              elapsedSeconds,
              reviewFilter: session.reviewFilter || 'all',
              pendingCount: grade.pendingCount,
              savedAt: nowIso,
            };
          }

          return {
            ...base,
            updatedAt: nowIso,
            history: nextHistory,
            mistakes: nextMistakes,
            drafts: nextDrafts,
            reviewDrafts: nextReviewDrafts,
            deletedDrafts: nextDeletedDrafts,
            deletedReviewDrafts: nextDeletedReviewDrafts,
          };
        },
        { immediateCloud, cloudDelayMs: 900, promptUnlock }
      );
    },
    [onUpdateArenaState]
  );

  // Auto-persist unsynced review phase (including partial self-grades) so reloads & other devices never lose progress
  useEffect(() => {
    if (!activeSession || activeSession.phase !== 'reviewing' || activeSession.synced) return undefined;
    const timer = window.setTimeout(() => {
      saveReviewSnapshot(activeSession, { immediateCloud: false });
    }, 850);
    return () => window.clearTimeout(timer);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [
    activeSession?.phase,
    activeSession?.attemptId,
    activeSession?.responses,
    activeSession?.reviewFilter,
    activeSession?.synced,
    saveReviewSnapshot,
  ]);

  const fileInputRef = useRef(null);
  const answerTextareaRef = useRef(null);

  const notify = useCallback(
    (msg) => {
      if (typeof showToast === 'function') showToast(msg);
    },
    [showToast]
  );

  const fetchWorkspaceArenaPayload = useCallback(async () => {
    const out = { exams: null, examError: '', history: null, mistakes: null, decayRows: null, decayError: '' };
    if (isElectron && window.electronAPI?.listExamPapers) {
      const res = await window.electronAPI.listExamPapers();
      if (res?.success && Array.isArray(res.exams)) {
        out.exams = res.exams;
        if (Array.isArray(res.parseErrors) && res.parseErrors.length > 0) {
          out.examError = `有 ${res.parseErrors.length} 份試卷 JSON 解析失敗：${res.parseErrors[0].file}`;
        }
      } else if (res?.error) {
        out.examError = `本機掃描試卷失敗：${res.error}`;
      }

      if (window.electronAPI?.readFileContent) {
        const statusRes = await window.electronAPI.readFileContent(ARENA_PATHS.CONSOLIDATED_STATUS);
        if (statusRes?.success && statusRes.content) {
          out.decayRows = parseConsolidatedLearningStatus(statusRes.content);
        } else {
          out.decayError = '尚未讀取到 Consolidated_Learning_Status.md';
        }
      }
      return out;
    }

    // Web / Vercel mode: load .exam.json & Consolidated_Learning_Status.md from Supabase Cloud Asset Manifest
    const manifest = getAssetManifest();
    const manifestFiles = manifest?.files || {};
    const examPaths = Object.keys(manifestFiles).filter(
      (p) =>
        p.startsWith('Test_Bank/') &&
        !p.includes('/archive/') &&
        p.toLowerCase().endsWith('.exam.json')
    );

    if (examPaths.length > 0) {
      const loaded = await Promise.all(
        examPaths.map(async (relPath) => {
          const res = await fetchCloudAssetText(relPath);
          if (!res?.success || !res.content) return null;
          try {
            const data = JSON.parse(res.content);
            const updatedMs = manifestFiles[relPath]?.updatedAt
              ? Date.parse(manifestFiles[relPath].updatedAt) || 0
              : 0;
            return { relativePath: relPath, mtimeMs: updatedMs, data };
          } catch {
            return null;
          }
        })
      );
      const validExams = loaded.filter(Boolean).sort((a, b) => {
        const da = String(a.data?.createdAt || '');
        const db = String(b.data?.createdAt || '');
        if (db !== da) return db.localeCompare(da);
        return (b.mtimeMs || 0) - (a.mtimeMs || 0);
      });
      out.exams = validExams;
    } else {
      out.exams = [];
    }

    if (manifestFiles[ARENA_PATHS.CONSOLIDATED_STATUS]) {
      const statusRes = await fetchCloudAssetText(ARENA_PATHS.CONSOLIDATED_STATUS);
      if (statusRes?.success && statusRes.content) {
        out.decayRows = parseConsolidatedLearningStatus(statusRes.content);
      }
    } else {
      out.decayError = '雲端資產清單載入中或尚未同步 Consolidated_Learning_Status.md（可點右上角重新同步）';
    }

    return out;
  }, [isElectron]);

  const applyWorkspaceArenaPayload = useCallback((payload) => {
    if (!payload) return;
    if (payload.exams) setExams(payload.exams);
    setExamLoadError(payload.examError || '');
    if (payload.decayRows) {
      setDecayRows(payload.decayRows);
      setDecayLoadError('');
    } else if (payload.decayError) {
      setDecayLoadError(payload.decayError);
    }
  }, []);

  const loadQuestionBanks = useCallback(async () => {
    const bankPaths = ARENA_PATHS.QUESTION_BANKS || {};
    const subjects = Object.keys(bankPaths);
    if (subjects.length === 0) return;
    setIsLoadingBanks(true);
    try {
      const manifest = !isElectron ? getAssetManifest() : null;
      const manifestFiles = manifest?.files || {};
      const entries = await Promise.all(
        subjects.map(async (subj) => {
          const relPath = bankPaths[subj];
          try {
            if (isElectron && window.electronAPI?.readFileContent) {
              const res = await window.electronAPI.readFileContent(relPath);
              if (res?.success && res.content) {
                return [subj, JSON.parse(res.content)];
              }
            } else {
              if (manifestFiles[relPath]) {
                const res = await fetchCloudAssetText(relPath);
                if (res?.success && res.content) {
                  return [subj, JSON.parse(res.content)];
                }
              }
              if (import.meta.env.DEV) {
                const resp = await fetch(`/__workspace/${relPath}`);
                if (resp.ok) {
                  const data = await resp.json();
                  return [subj, data];
                }
              }
            }
          } catch {
            // ignore individual bank parse/fetch errors
          }
          return [subj, null];
        })
      );
      setQuestionBanks((prev) => {
        const next = { ...prev };
        for (const [subj, data] of entries) {
          if (data) next[subj] = data;
        }
        return next;
      });
    } finally {
      setIsLoadingBanks(false);
    }
  }, [isElectron]);

  const loadWorkspaceArenaData = useCallback(async () => {
    setIsLoadingExams(true);
    try {
      const [payload] = await Promise.all([
        fetchWorkspaceArenaPayload(),
        loadQuestionBanks(),
      ]);
      applyWorkspaceArenaPayload(payload);
    } finally {
      setIsLoadingExams(false);
    }
  }, [fetchWorkspaceArenaPayload, applyWorkspaceArenaPayload, loadQuestionBanks]);

  useEffect(() => {
    let cancelled = false;
    fetchWorkspaceArenaPayload().then((payload) => {
      if (!cancelled) applyWorkspaceArenaPayload(payload);
    });
    loadQuestionBanks();
    return () => {
      cancelled = true;
    };
  }, [fetchWorkspaceArenaPayload, applyWorkspaceArenaPayload, loadQuestionBanks, assetManifestVersion]);

  // Live auto-refresh when Electron detects a new/modified .exam.json in Test_Bank
  useEffect(() => {
    if (!isElectron || !window.electronAPI?.onExamPapersUpdated) return undefined;
    const unsub = window.electronAPI.onExamPapersUpdated(() => {
      loadWorkspaceArenaData();
    });
    return () => {
      if (typeof unsub === 'function') unsub();
    };
  }, [isElectron, loadWorkspaceArenaData]);

  // Persist unfinished taking drafts automatically (local + cross-platform cloud)
  const saveDraftForSession = useCallback(
    (session, { immediateCloud = false, promptUnlock = false } = {}) => {
      if (!session || session.phase !== 'taking' || !session.exam?.id || !onUpdateArenaState) return undefined;
      const exam = session.exam;
      const examId = exam.id;
      const isSynthetic = !session.relativePath || examId.startsWith('mistake-retry-') || examId.startsWith('bank-drill-');
      const nowIso = new Date().toISOString();
      return onUpdateArenaState(
        (prev) => {
          const base = prev || createEmptyArenaState();
          return {
            ...base,
            updatedAt: nowIso,
            drafts: {
              ...(base.drafts || {}),
              [examId]: {
                examId,
                examTitle: exam.title || '',
                subject: exam.subject || '',
                relativePath: session.relativePath || '',
                examSnapshot: isSynthetic ? exam : null,
                currentIndex: session.currentIndex,
                responses: session.responses,
                flaggedIds: session.flaggedIds || [],
                eliminated: session.eliminated || {},
                secondsLeft: session.secondsLeft,
                elapsedSeconds: session.elapsedSeconds,
                savedAt: nowIso,
              },
            },
          };
        },
        { immediateCloud, cloudDelayMs: 1400, promptUnlock }
      );
    },
    [onUpdateArenaState]
  );

  const clearDraftForExam = useCallback(
    (examId, { immediateCloud = false } = {}) => {
      if (!examId || !onUpdateArenaState) return undefined;
      const nowIso = new Date().toISOString();
      return onUpdateArenaState(
        (prev) => {
          const base = prev || createEmptyArenaState();
          const nextDrafts = { ...(base.drafts || {}) };
          delete nextDrafts[examId];
          return {
            ...base,
            updatedAt: nowIso,
            drafts: nextDrafts,
            deletedDrafts: {
              ...(base.deletedDrafts || {}),
              [examId]: nowIso,
            },
          };
        },
        { immediateCloud }
      );
    },
    [onUpdateArenaState]
  );

  const discardReviewDraft = useCallback(
    (attemptId, { immediateCloud = true } = {}) => {
      if (!attemptId || !onUpdateArenaState) return undefined;
      const nowIso = new Date().toISOString();
      return onUpdateArenaState(
        (prev) => {
          const base = prev || createEmptyArenaState();
          const nextReviewDrafts = { ...(base.reviewDrafts || {}) };
          delete nextReviewDrafts[attemptId];
          return {
            ...base,
            updatedAt: nowIso,
            reviewDrafts: nextReviewDrafts,
            deletedReviewDrafts: {
              ...(base.deletedReviewDrafts || {}),
              [attemptId]: nowIso,
            },
          };
        },
        { immediateCloud }
      );
    },
    [onUpdateArenaState]
  );

  // Debounced autosave of responses/flags/scratchpad while taking (syncs cross-platform)
  useEffect(() => {
    if (!activeSession || activeSession.phase !== 'taking') return undefined;
    const timer = window.setTimeout(() => {
      saveDraftForSession(activeSession, { immediateCloud: false });
    }, 900);
    return () => window.clearTimeout(timer);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [
    activeSession?.phase,
    activeSession?.currentIndex,
    activeSession?.responses,
    activeSession?.flaggedIds,
    activeSession?.eliminated,
    saveDraftForSession,
  ]);

  // Flush unfinished taking or reviewing session immediately when hiding/closing tab
  useEffect(() => {
    const flushNow = () => {
      const cur = activeSessionRef.current;
      if (!cur) return;
      if (cur.phase === 'taking') {
        saveDraftForSession(cur, { immediateCloud: true });
      } else if (cur.phase === 'reviewing' && !cur.synced) {
        saveReviewSnapshot(cur, { immediateCloud: true });
      }
    };
    const onVisibility = () => {
      if (document.visibilityState === 'hidden') flushNow();
    };
    window.addEventListener('beforeunload', flushNow);
    document.addEventListener('visibilitychange', onVisibility);
    return () => {
      window.removeEventListener('beforeunload', flushNow);
      document.removeEventListener('visibilitychange', onVisibility);
    };
  }, [saveDraftForSession, saveReviewSnapshot]);

  // Persist history & mistakes via unified cross-platform store
  const persistArenaStore = useCallback(
    async (nextHistory, nextMistakes, options = {}) => {
      if (!onUpdateArenaState) return null;
      return onUpdateArenaState(
        (prev) => ({
          ...(prev || createEmptyArenaState()),
          updatedAt: new Date().toISOString(),
          history: nextHistory,
          mistakes: nextMistakes,
        }),
        { immediateCloud: true, promptUnlock: options.promptUnlock !== false }
      );
    },
    [onUpdateArenaState]
  );

  // Countdown timer when taking an exam
  const isTaking = activeSession?.phase === 'taking' && !activeSession?.timerPaused && !confirmModal;
  useEffect(() => {
    if (!isTaking) return undefined;
    const timer = setInterval(() => {
      setActiveSession((prev) => {
        if (!prev || prev.phase !== 'taking' || prev.timerPaused) return prev;
        const nextLeft = Math.max(0, (prev.secondsLeft || 0) - 1);
        return {
          ...prev,
          secondsLeft: nextLeft,
          elapsedSeconds: (prev.elapsedSeconds || 0) + 1,
        };
      });
    }, 1000);
    return () => clearInterval(timer);
  }, [isTaking]);

  // Start or resume an exam
  const startExamSession = useCallback(
    (examData, relativePath = '', { resumeDraft = false, attemptId = null } = {}) => {
      const timeMins = Number(examData.timeLimitMinutes || 60);
      const draft = resumeDraft && examData?.id ? draftsMap[examData.id] : null;
      if (!resumeDraft && examData?.id) {
        clearDraftForExam(examData.id, { immediateCloud: true });
      }
      setConfirmModal(null);
      setNavFilter('all');
      setMobileNavOpen(false);
      setScratchpadOpen(false);
      setActiveSession({
        attemptId: attemptId || `att-${Date.now()}`,
        exam: examData,
        relativePath: relativePath || draft?.relativePath || '',
        phase: 'taking',
        currentIndex: draft ? Math.min(draft.currentIndex || 0, Math.max(0, (examData.questions?.length || 1) - 1)) : 0,
        responses: draft?.responses || {},
        flaggedIds: Array.isArray(draft?.flaggedIds) ? draft.flaggedIds : [],
        eliminated: draft?.eliminated || {},
        secondsLeft: typeof draft?.secondsLeft === 'number' ? draft.secondsLeft : timeMins * 60,
        timerPaused: false,
        elapsedSeconds: draft?.elapsedSeconds || 0,
        reviewFilter: 'all',
        synced: false,
      });
    },
    [draftsMap, clearDraftForExam]
  );

  const resumeReviewDraft = useCallback(
    (draft, { returnTab = null } = {}) => {
      if (!draft) return;
      const matchedEntry = exams.find(
        (e) =>
          (draft.relativePath && e.relativePath === draft.relativePath) ||
          (draft.examId && e.data?.id === draft.examId)
      );
      const examObj = draft.examSnapshot || matchedEntry?.data || null;
      if (!examObj) {
        notify('找不到對應的試卷原檔，請先點擊「重新掃描」或確認雲端教材已同步');
        return;
      }
      setConfirmModal(null);
      setActiveSession({
        attemptId: draft.attemptId || `att-${Date.now()}`,
        exam: examObj,
        relativePath: draft.relativePath || matchedEntry?.relativePath || '',
        phase: 'reviewing',
        currentIndex: 0,
        responses: draft.responses || {},
        flaggedIds: draft.flaggedIds || [],
        eliminated: draft.eliminated || {},
        secondsLeft: 0,
        elapsedSeconds: draft.elapsedSeconds || 0,
        timerPaused: true,
        reviewFilter: draft.reviewFilter || (draft.pendingCount > 0 ? 'pending' : 'all'),
        chapterFilter: 'ALL',
        synced: false,
        returnTab,
      });
    },
    [exams, notify]
  );

  const openHistoryAttemptDetail = useCallback(
    async (attempt, { returnTab = 'history' } = {}) => {
      if (!attempt) return;
      const pendingCnt = Number(attempt.pendingCount || 0);
      const rd = reviewDraftsMap[attempt.id] || null;
      if (rd && (attempt.status === 'partial_review' || pendingCnt > 0)) {
        resumeReviewDraft(rd, { returnTab });
        return;
      }

      let resolved = resolveAttemptDetail({
        attempt,
        exams,
        reviewDraftsMap,
        mistakeBank,
      });

      // On-demand load .exam.json if not currently in exams list (e.g. Web cold load or archived path)
      if (resolved && !resolved.hasFullExam && attempt.relativePath) {
        try {
          let rawText = '';
          if (isElectron && window.electronAPI?.readFileContent) {
            const res = await window.electronAPI.readFileContent(attempt.relativePath);
            if (res?.success && res.content) rawText = res.content;
          } else {
            const res = await fetchCloudAssetText(attempt.relativePath);
            if (res?.success && res.content) rawText = res.content;
          }
          if (rawText) {
            const parsed = JSON.parse(rawText);
            if (Array.isArray(parsed?.questions) && parsed.questions.length > 0) {
              resolved = resolveAttemptDetail({
                attempt,
                exams: [{ relativePath: attempt.relativePath, data: parsed }, ...exams],
                reviewDraftsMap,
                mistakeBank,
              });
            }
          }
        } catch {
          // fall back to best resolved detail
        }
      }

      if (!resolved) {
        notify('無法載入此筆作答紀錄');
        return;
      }

      setConfirmModal(null);
      setActiveSession({
        attemptId: attempt.id,
        attemptMeta: attempt,
        exam: resolved.exam,
        relativePath: resolved.relativePath || attempt.relativePath || '',
        phase: 'history_detail',
        currentIndex: 0,
        responses: resolved.responses || {},
        originalResponses: resolved.responses || {},
        flaggedIds: resolved.flaggedIds || [],
        eliminated: resolved.eliminated || {},
        secondsLeft: 0,
        elapsedSeconds: attempt.elapsedSeconds || 0,
        timerPaused: true,
        reviewFilter: 'all',
        chapterFilter: 'ALL',
        synced: Boolean(attempt.learningStatusSynced),
        detailLevel: resolved.detailLevel,
        hasFullExam: resolved.hasFullExam,
        unrecordedQuestionIds: resolved.unrecordedQuestionIds || [],
        recoveredMistakeCount: resolved.recoveredMistakeCount || 0,
        totalExpectedQuestions: resolved.totalExpectedQuestions || 0,
        isEditingGrades: pendingCnt > 0 && resolved.detailLevel === 'full',
        hasUnsavedEdits: false,
        returnTab,
      });
    },
    [exams, reviewDraftsMap, mistakeBank, isElectron, resumeReviewDraft, notify]
  );

  const resumeTakingDraftEntry = useCallback(
    (draft) => {
      if (!draft) return;
      const matchedEntry = exams.find(
        (e) =>
          (draft.relativePath && e.relativePath === draft.relativePath) ||
          (draft.examId && e.data?.id === draft.examId)
      );
      const examObj = draft.examSnapshot || matchedEntry?.data || null;
      if (!examObj) {
        notify('找不到此未完成考卷的原檔，請先點擊「重新掃描」或等待雲端教材同步');
        return;
      }
      startExamSession(examObj, draft.relativePath || matchedEntry?.relativePath || '', { resumeDraft: true });
    },
    [exams, notify, startExamSession]
  );

  // Import local .exam.json
  const handleImportExamJson = useCallback(
    (e) => {
      const file = e.target.files?.[0];
      if (!file) return;
      const reader = new FileReader();
      reader.onload = () => {
        try {
          const parsed = JSON.parse(String(reader.result || '{}'));
          if (!Array.isArray(parsed.questions) || parsed.questions.length === 0) {
            notify('匯入失敗：JSON 缺少有效的 questions 陣列');
            return;
          }
          const entry = {
            relativePath: `imported/${file.name}`,
            mtimeMs: Date.now(),
            data: parsed,
          };
          setExams((prev) => [entry, ...prev.filter((x) => x.data?.id !== parsed.id)]);
          notify(`已匯入試卷：${parsed.title || file.name}`);
        } catch (err) {
          notify(`JSON 解析失敗：${err.message}`);
        }
      };
      reader.readAsText(file);
      e.target.value = '';
    },
    [notify]
  );

  // Update answer, confidence, or scratchpad
  const updateQuestionResponse = useCallback((questionId, patch) => {
    setActiveSession((prev) => {
      if (!prev) return prev;
      const existing = prev.responses[questionId] || {};
      return {
        ...prev,
        hasUnsavedEdits: prev.phase === 'history_detail' ? true : prev.hasUnsavedEdits,
        responses: {
          ...prev.responses,
          [questionId]: { ...existing, ...patch },
        },
      };
    });
  }, []);

  const toggleFlagQuestion = useCallback((questionId) => {
    setActiveSession((prev) => {
      if (!prev) return prev;
      const list = Array.isArray(prev.flaggedIds) ? prev.flaggedIds : [];
      const exists = list.includes(questionId);
      return {
        ...prev,
        flaggedIds: exists ? list.filter((id) => id !== questionId) : [...list, questionId],
      };
    });
  }, []);

  const toggleEliminateOption = useCallback((questionId, optKey) => {
    setActiveSession((prev) => {
      if (!prev) return prev;
      const elimMap = prev.eliminated || {};
      const currentList = Array.isArray(elimMap[questionId]) ? elimMap[questionId] : [];
      const exists = currentList.includes(optKey);
      const nextList = exists ? currentList.filter((k) => k !== optKey) : [...currentList, optKey];

      // If eliminating the currently selected option, clear selection
      const currentResp = prev.responses[questionId] || {};
      const nextResponses =
        !exists && currentResp.answer === optKey
          ? { ...prev.responses, [questionId]: { ...currentResp, answer: '' } }
          : prev.responses;

      return {
        ...prev,
        responses: nextResponses,
        eliminated: { ...elimMap, [questionId]: nextList },
      };
    });
  }, []);

  const handleSelectMcqOption = useCallback((questionId, optKey) => {
    setActiveSession((prev) => {
      if (!prev) return prev;
      const elimMap = prev.eliminated || {};
      const currentElim = Array.isArray(elimMap[questionId]) ? elimMap[questionId] : [];
      const cleanedElim = currentElim.includes(optKey)
        ? { ...elimMap, [questionId]: currentElim.filter((k) => k !== optKey) }
        : elimMap;
      const existing = prev.responses[questionId] || {};
      return {
        ...prev,
        eliminated: cleanedElim,
        responses: {
          ...prev.responses,
          [questionId]: { ...existing, answer: optKey },
        },
      };
    });
  }, []);

  const insertMathSnippet = useCallback(
    (questionId, snippet) => {
      const el = answerTextareaRef.current;
      const currentVal = String(activeSession?.responses?.[questionId]?.answer || '');
      if (!el) {
        updateQuestionResponse(questionId, { answer: `${currentVal}${snippet.insert}` });
        return;
      }
      const start = el.selectionStart ?? currentVal.length;
      const end = el.selectionEnd ?? currentVal.length;
      const nextVal = currentVal.slice(0, start) + snippet.insert + currentVal.slice(end);
      updateQuestionResponse(questionId, { answer: nextVal });
      const nextCursor = start + snippet.insert.length - (snippet.cursorBack || 0);
      window.requestAnimationFrame(() => {
        if (answerTextareaRef.current) {
          answerTextareaRef.current.focus();
          answerTextareaRef.current.setSelectionRange(nextCursor, nextCursor);
        }
      });
    },
    [activeSession, updateQuestionResponse]
  );

  // Submit active exam -> transition to reviewing phase AND immediately preserve record + cross-platform draft
  const handleSubmitExam = useCallback(() => {
    setConfirmModal(null);
    const prev = activeSessionRef.current;
    if (!prev || !prev.exam) return;

    const questions = prev.exam?.questions || [];
    const nextResponses = { ...prev.responses };

    for (const q of questions) {
      if (q.type === 'fill') {
        const resp = nextResponses[q.id] || {};
        if (!resp.selfGrade && resp.answer) {
          const suggested = suggestFillSelfGrade(q, resp.answer);
          if (suggested) {
            nextResponses[q.id] = { ...resp, selfGrade: suggested };
          }
        }
      }
    }

    const attemptId = prev.attemptId || `att-${Date.now()}`;
    const reviewSession = {
      ...prev,
      attemptId,
      phase: 'reviewing',
      responses: nextResponses,
      timerPaused: true,
      reviewFilter: 'all',
      synced: false,
    };

    setActiveSession(reviewSession);
    saveReviewSnapshot(reviewSession, { immediateCloud: true, promptUnlock: true, clearDraft: true });
    const g = gradeExamSession(prev.exam, nextResponses);
    notify(
      g.pendingCount > 0
        ? `已保留作答紀錄（尚有 ${g.pendingCount} 題待自評，可隨時跨裝置繼續自評）`
        : '已儲存本次作答紀錄！可再點右上角同步狀態表與閃卡庫'
    );
  }, [saveReviewSnapshot, notify]);

  // Keyboard shortcuts during taking phase
  useEffect(() => {
    if (!activeSession || activeSession.phase !== 'taking' || confirmModal) return undefined;

    const onKeyDown = (e) => {
      const tag = String(e.target?.tagName || '').toLowerCase();
      const isTyping = tag === 'textarea' || tag === 'input' || tag === 'select' || e.target?.isContentEditable;
      if (e.ctrlKey || e.metaKey || e.altKey) return;

      const questions = activeSession.exam?.questions || [];
      const currentQ = questions[activeSession.currentIndex];
      if (!currentQ) return;

      if (isTyping) return;

      if (e.key === 'ArrowLeft') {
        e.preventDefault();
        setActiveSession((p) => (p ? { ...p, currentIndex: Math.max(0, p.currentIndex - 1) } : p));
      } else if (e.key === 'ArrowRight') {
        e.preventDefault();
        setActiveSession((p) =>
          p ? { ...p, currentIndex: Math.min(questions.length - 1, p.currentIndex + 1) } : p
        );
      } else if (e.key === '1') {
        e.preventDefault();
        updateQuestionResponse(currentQ.id, { confidence: 'confident' });
      } else if (e.key === '2') {
        e.preventDefault();
        updateQuestionResponse(currentQ.id, { confidence: 'guessed' });
      } else if (e.key === '3') {
        e.preventDefault();
        updateQuestionResponse(currentQ.id, { confidence: 'forgot' });
      } else if (e.key.toLowerCase() === 'f') {
        e.preventDefault();
        toggleFlagQuestion(currentQ.id);
      } else if (e.key.toLowerCase() === 's') {
        e.preventDefault();
        setScratchpadOpen((p) => !p);
      } else if (currentQ.type === 'mcq' && /^[a-e]$/i.test(e.key)) {
        const upper = e.key.toUpperCase();
        const valid = (currentQ.options || []).some((o) => o.key === upper);
        if (valid) {
          e.preventDefault();
          handleSelectMcqOption(currentQ.id, upper);
        }
      }
    };

    window.addEventListener('keydown', onKeyDown);
    return () => window.removeEventListener('keydown', onKeyDown);
  }, [activeSession, confirmModal, updateQuestionResponse, toggleFlagQuestion, handleSelectMcqOption]);

  const currentGrade = useMemo(() => {
    if (!activeSession || (activeSession.phase !== 'reviewing' && activeSession.phase !== 'history_detail')) return null;
    if (!activeSession.exam) return null;
    return gradeExamSession(activeSession.exam, activeSession.responses);
  }, [activeSession]);

  // Save attempt (even when partial / ungraded!), update mistake bank, and when fully graded sync Learning_Status.md + Flashcards
  const handleSyncReviewToWorkspace = useCallback(async () => {
    if (!activeSession || !currentGrade || !activeSession.exam) return;
    setIsSyncingResults(true);
    try {
      const { exam, responses, elapsedSeconds } = activeSession;
      const attemptId = activeSession.attemptId || `att-${Date.now()}`;
      const today = getTodayISO();
      const nowIso = new Date().toISOString();
      const hasPending = currentGrade.pendingCount > 0;
      let savedAttemptRecord = null;

      // Always save attempt record + already-graded mistakes + review draft (if pending) across platforms!
      const saveRes = await onUpdateArenaState?.((prev) => {
        const base = prev || createEmptyArenaState();
        const existingAttempt = (base.history || []).find((h) => h.id === attemptId);
        const attemptRecord = buildAttemptRecord({
          id: attemptId,
          exam,
          relativePath: activeSession.relativePath || '',
          grade: currentGrade,
          responses,
          flaggedIds: activeSession.flaggedIds || [],
          eliminated: activeSession.eliminated || {},
          elapsedSeconds: elapsedSeconds || 0,
          status: hasPending ? 'partial_review' : 'graded',
          learningStatusSynced: !hasPending,
          date: existingAttempt?.date || today,
          timestamp: existingAttempt?.timestamp || nowIso,
          updatedAt: nowIso,
        });
        savedAttemptRecord = attemptRecord;
        const nextHistory = mergeArenaHistory([attemptRecord], base.history || []);
        const nextMistakes = computeMistakesFromGrade({
          exam,
          responses,
          grade: currentGrade,
          attemptId,
          existingMistakes: base.mistakes || [],
          today,
        });

        const nextReviewDrafts = { ...(base.reviewDrafts || {}) };
        const nextDeletedReviewDrafts = { ...(base.deletedReviewDrafts || {}) };
        if (hasPending) {
          nextReviewDrafts[attemptId] = {
            attemptId,
            examId: exam.id || '',
            examTitle: exam.title || '未命名試卷',
            subject: exam.subject || '其他',
            relativePath: activeSession.relativePath || '',
            examSnapshot: exam,
            responses,
            flaggedIds: activeSession.flaggedIds || [],
            eliminated: activeSession.eliminated || {},
            elapsedSeconds: elapsedSeconds || 0,
            reviewFilter: activeSession.reviewFilter || 'all',
            pendingCount: currentGrade.pendingCount,
            savedAt: nowIso,
          };
        } else {
          delete nextReviewDrafts[attemptId];
          nextDeletedReviewDrafts[attemptId] = nowIso;
        }

        return {
          ...base,
          updatedAt: nowIso,
          history: nextHistory,
          mistakes: nextMistakes,
          reviewDrafts: nextReviewDrafts,
          deletedReviewDrafts: nextDeletedReviewDrafts,
        };
      }, { immediateCloud: true, promptUnlock: true });

      if (hasPending) {
        setActiveSession((prev) =>
          prev
            ? {
                ...prev,
                attemptId,
                attemptMeta: savedAttemptRecord || prev.attemptMeta,
                originalResponses: responses,
                isEditingGrades: false,
                hasUnsavedEdits: false,
              }
            : prev
        );
        const cloudNote = !isElectron && saveRes?.cloudRes?.authRequired
          ? '（唯讀模式僅暫存本機，解鎖後自動同步）'
          : '（已跨平台保存）';
        notify(`已儲存紀錄（尚有 ${currentGrade.pendingCount} 題待自評）${cloudNote}，日後可於「作答紀錄」繼續自評`);
        return;
      }

      let syncedFilesCount = 0;
      if (isElectron && window.electronAPI?.readFileContent && window.electronAPI?.writeFileContent) {
        const chapterUpdates = computeChapterUpdatesFromGrade(exam, responses, currentGrade);

        const targetStatusFiles = [ARENA_PATHS.CONSOLIDATED_STATUS];
        if (ARENA_PATHS.SUBJECT_STATUS[exam.subject]) {
          targetStatusFiles.push(ARENA_PATHS.SUBJECT_STATUS[exam.subject]);
        }

        for (const relPath of targetStatusFiles) {
          const readRes = await window.electronAPI.readFileContent(relPath);
          if (readRes?.success && readRes.content) {
            const updatedMd = updateLearningStatusMarkdown(readRes.content, chapterUpdates);
            if (updatedMd !== readRes.content) {
              await window.electronAPI.writeFileContent({
                relativePath: relPath,
                content: updatedMd,
              });
              syncedFilesCount += 1;
            }
          }
        }

        if (currentGrade.blindSpotQuestions.length > 0 && onUpdateFlashcards) {
          const extractedCards = currentGrade.blindSpotQuestions
            .map((item) => {
              const reasons = [];
              if (item.graded?.status === 'wrong') reasons.push('答錯');
              if (item.graded?.status === 'partial') reasons.push('部分對');
              if (item.response?.confidence === 'guessed') reasons.push('靠猜');
              if (item.response?.confidence === 'forgot') reasons.push('忘記公式/定義');
              return createCardFromExamQuestion({
                exam,
                question: item.question,
                reasons,
                source: 'exam_blindspot',
                todayISO: today,
              });
            })
            .filter(Boolean);

          if (extractedCards.length > 0) {
            let addedCount = 0;
            await onUpdateFlashcards(
              (prev) => {
                const res = addCardsWithDedup(prev, extractedCards, today);
                addedCount = res.addedCount;
                return res.nextStore;
              },
              { syncMarkdown: true, immediateCloud: true }
            );
            if (addedCount > 0) syncedFilesCount += 1;
          }
        }

        const refreshedStatus = await window.electronAPI.readFileContent(ARENA_PATHS.CONSOLIDATED_STATUS);
        if (refreshedStatus?.success && refreshedStatus.content) {
          setDecayRows(parseConsolidatedLearningStatus(refreshedStatus.content));
        }
      } else {
        const auth = await getCloudAuthState();
        if (currentGrade.blindSpotQuestions.length > 0 && onUpdateFlashcards) {
          const extractedCards = currentGrade.blindSpotQuestions
            .map((item) => {
              const reasons = [];
              if (item.graded?.status === 'wrong') reasons.push('答錯');
              if (item.graded?.status === 'partial') reasons.push('部分對');
              if (item.response?.confidence === 'guessed') reasons.push('靠猜');
              if (item.response?.confidence === 'forgot') reasons.push('忘記公式/定義');
              return createCardFromExamQuestion({
                exam,
                question: item.question,
                reasons,
                source: 'exam_blindspot',
                todayISO: today,
              });
            })
            .filter(Boolean);
          if (extractedCards.length > 0) {
            let addedCount = 0;
            await onUpdateFlashcards(
              (prev) => {
                const res = addCardsWithDedup(prev, extractedCards, today);
                addedCount = res.addedCount;
                return res.nextStore;
              },
              { syncMarkdown: Boolean(auth?.canWrite), immediateCloud: true }
            );
            if (addedCount > 0) syncedFilesCount += 1;
          }
        }

        if (auth?.canWrite) {
          const pushManifestFn = (nextManifest) => pushCloudDoc(SYNC_KEYS.ASSET_MANIFEST, nextManifest);
          const chapterUpdates = computeChapterUpdatesFromGrade(exam, responses, currentGrade);
          const targetStatusFiles = [ARENA_PATHS.CONSOLIDATED_STATUS];
          if (ARENA_PATHS.SUBJECT_STATUS[exam.subject]) {
            targetStatusFiles.push(ARENA_PATHS.SUBJECT_STATUS[exam.subject]);
          }
          for (const relPath of targetStatusFiles) {
            const readRes = await fetchCloudAssetText(relPath);
            if (readRes?.success && readRes.content) {
              const updatedMd = updateLearningStatusMarkdown(readRes.content, chapterUpdates);
              if (updatedMd !== readRes.content) {
                const upRes = await uploadTextAssetToCloud(updatedMd, relPath, pushManifestFn);
                if (upRes?.success) syncedFilesCount += 1;
              }
            }
          }
          const refreshedStatus = await fetchCloudAssetText(ARENA_PATHS.CONSOLIDATED_STATUS);
          if (refreshedStatus?.success && refreshedStatus.content) {
            setDecayRows(parseConsolidatedLearningStatus(refreshedStatus.content));
          }
        }
      }

      setActiveSession((prev) =>
        prev
          ? {
              ...prev,
              attemptId,
              attemptMeta: savedAttemptRecord || prev.attemptMeta,
              originalResponses: responses,
              isEditingGrades: false,
              hasUnsavedEdits: false,
              synced: true,
            }
          : prev
      );
      notify(
        syncedFilesCount > 0
          ? `已儲存成績並同步更新 ${syncedFilesCount} 份狀態表／閃卡庫`
          : isElectron
            ? '已儲存本次作答紀錄與錯題本（跨平台同步完成）'
            : '已儲存至本機（若需同步至雲端與狀態表，請先點鎖頭解鎖編輯）'
      );
    } finally {
      setIsSyncingResults(false);
    }
  }, [activeSession, currentGrade, onUpdateArenaState, isElectron, notify, onUpdateFlashcards]);

  // Launch a targeted retry session for the blind-spot / wrong questions of a specific attempt
  const startAttemptBlindspotRetry = useCallback(
    (exam, blindSpotList = []) => {
      if (!exam || !Array.isArray(blindSpotList) || blindSpotList.length === 0) {
        notify('本次紀錄沒有待重練的盲區題目');
        return;
      }
      const passagesMap = new Map();
      const examPassages = Array.isArray(exam.passages) ? exam.passages : [];
      const questions = blindSpotList.map((q, idx) => {
        if (q.passageId) {
          const p = examPassages.find((item) => item.id === q.passageId);
          if (p) passagesMap.set(p.id, p);
        }
        return {
          ...q,
          number: idx + 1,
          isSpacedRecall: true,
        };
      });
      const totalPoints = questions.reduce((sum, q) => sum + Number(q.points || 5), 0);
      const syntheticExam = {
        schemaVersion: '1.0',
        id: `mistake-retry-${Date.now()}`,
        title: `單卷盲區重練：${exam.title}（${questions.length} 題）`,
        subject: exam.subject || '綜合',
        track: exam.track || 'UST_A4_NTHU_CS',
        mode: 'mistake_retry',
        createdAt: getTodayISO(),
        timeLimitMinutes: Math.max(10, questions.length * 4),
        totalPoints,
        targetScore: 100,
        instructions: '針對本次作答紀錄中的答錯、部分對、靠猜或忘記公式題目進行定向重測！',
        passages: Array.from(passagesMap.values()),
        sections: [{ id: 'attempt-retry-sec', title: '本次盲區定向重測', description: '無提示作答並重新標註信心狀態' }],
        questions,
      };
      startExamSession(syntheticExam, '');
    },
    [startExamSession, notify]
  );

  const handlePromoteReviewQuestionToFlashcard = useCallback(
    async (exam, question, graded, response) => {
      if (!onUpdateFlashcards || !exam || !question) return;
      const reasons = [];
      if (graded?.status === 'wrong') reasons.push('答錯');
      if (graded?.status === 'partial') reasons.push('部分對');
      if (response?.confidence === 'guessed') reasons.push('靠猜');
      if (response?.confidence === 'forgot') reasons.push('忘記公式/定義');
      const card = createCardFromExamQuestion({
        exam,
        question,
        reasons,
        source: 'exam_blindspot',
        todayISO: getTodayISO(),
      });
      if (!card) return;
      let added = 0;
      await onUpdateFlashcards(
        (prev) => {
          const res = addCardsWithDedup(prev, [card], getTodayISO());
          added = res.addedCount;
          return res.nextStore;
        },
        { syncMarkdown: true, immediateCloud: true }
      );
      notify(added > 0 ? `已將 Q${question.number} 加入主動回憶閃卡庫` : '此題已收錄於閃卡庫中');
    },
    [onUpdateFlashcards, notify]
  );

  // Launch Mistake Retry Session
  const startMistakeRetrySession = useCallback(
    (subject = 'ALL') => {
      const activeMistakes = mistakeBank.filter(
        (m) => !m.resolved && (subject === 'ALL' || m.subject === subject)
      );
      if (activeMistakes.length === 0) {
        notify('目前沒有待攻克的錯題');
        return;
      }

      const passagesMap = new Map();
      const questions = activeMistakes.map((m, idx) => {
        if (m.passage) passagesMap.set(m.passage.id, m.passage);
        return {
          ...m.question,
          number: idx + 1,
          isSpacedRecall: true,
        };
      });

      const totalPoints = questions.reduce((sum, q) => sum + Number(q.points || 5), 0);

      const syntheticExam = {
        schemaVersion: '1.0',
        id: `mistake-retry-${Date.now()}`,
        title: `錯題與盲區回馬槍重練（${subject === 'ALL' ? '全科' : subject} · ${questions.length} 題）`,
        subject: subject === 'ALL' ? (activeMistakes[0]?.subject || '綜合') : subject,
        track: 'UST_A4_NTHU_CS',
        mode: 'mistake_retry',
        createdAt: getTodayISO(),
        timeLimitMinutes: Math.max(15, questions.length * 4),
        totalPoints,
        targetScore: 100,
        instructions: '本卷由歷史「答錯 / 靠猜 / 忘記公式」盲區題目組成，全對且標註「會寫」後自動從錯題本解除！',
        passages: Array.from(passagesMap.values()),
        sections: [{ id: 'retry-sec', title: '錯題盲區重測', description: '無提示作答並重新標註信心狀態' }],
        questions,
      };

      startExamSession(syntheticExam, '');
    },
    [mistakeBank, startExamSession, notify]
  );

  const toggleMistakeResolved = useCallback(
    async (key) => {
      const nextMistakes = mistakeBank.map((m) =>
        m.key === key
          ? { ...m, resolved: !m.resolved, resolvedAt: !m.resolved ? getTodayISO() : null }
          : m
      );
      await persistArenaStore(history, nextMistakes);
    },
    [mistakeBank, history, persistArenaStore]
  );

  // Consume external deep-link launches (DashboardHome / CommandPalette)
  useEffect(() => {
    if (!launchTarget) return;
    if (launchTarget.subTab) {
      setSubTab(launchTarget.subTab);
    }
    if (launchTarget.action) {
      setPendingFlashcardAction(launchTarget.action);
    }
    onConsumeLaunchTarget?.();
  }, [launchTarget, onConsumeLaunchTarget]);

  // Derived metrics
  const projection = useMemo(() => computeWeightedProjection(history), [history]);
  const unresolvedMistakes = useMemo(() => mistakeBank.filter((m) => !m.resolved), [mistakeBank]);
  const overdueDecayRows = useMemo(() => decayRows.filter((r) => r.isOverdue), [decayRows]);
  const flashcardStats = useMemo(() => computeFlashcardStats(flashcardsStore), [flashcardsStore]);
  const leechFlashcards = useMemo(
    () => (flashcardsStore?.cards || []).filter((c) => isCardLeech(c)),
    [flashcardsStore]
  );
  const flashcardSourceRefSet = useMemo(
    () => new Set((flashcardsStore?.cards || []).map((c) => c.sourceRef).filter(Boolean)),
    [flashcardsStore]
  );

  const handlePromoteMistakeToFlashcard = useCallback(
    async (mistake) => {
      if (!onUpdateFlashcards || !mistake) return;
      const card = createCardFromMistake(mistake, getTodayISO());
      if (!card) return;
      let added = 0;
      await onUpdateFlashcards(
        (prev) => {
          const res = addCardsWithDedup(prev, [card], getTodayISO());
          added = res.addedCount;
          return res.nextStore;
        },
        { syncMarkdown: true, immediateCloud: true }
      );
      notify(added > 0 ? '已將此錯題轉為結構化閃卡並同步 MD' : '此錯題已存在於閃卡庫中');
    },
    [onUpdateFlashcards, notify]
  );

  const handlePromoteAllMistakesToFlashcards = useCallback(
    async (list) => {
      if (!onUpdateFlashcards || !list || list.length === 0) return;
      const today = getTodayISO();
      const cards = list.map((m) => createCardFromMistake(m, today)).filter(Boolean);
      let added = 0;
      let skipped = 0;
      await onUpdateFlashcards(
        (prev) => {
          const res = addCardsWithDedup(prev, cards, today);
          added = res.addedCount;
          skipped = res.skippedCount;
          return res.nextStore;
        },
        { syncMarkdown: true, immediateCloud: true }
      );
      notify(
        added > 0
          ? `已批量收錄 ${added} 張錯題閃卡（略過 ${skipped} 張重複）並同步 MD`
          : '目前篩選的錯題皆已收錄在閃卡庫中'
      );
    },
    [onUpdateFlashcards, notify]
  );

  const subjectFilterOptions = useMemo(() => {
    const base = ['ALL', '微積分', '計算機概論', '英文'];
    const extras = new Set();
    for (const e of exams) {
      const s = e.data?.subject;
      if (s && !base.includes(s)) extras.add(s);
    }
    for (const c of flashcardsStore?.cards || []) {
      if (c.subject && !base.includes(c.subject)) extras.add(c.subject);
    }
    return [...base, ...Array.from(extras)];
  }, [exams, flashcardsStore]);

  const filteredExams = useMemo(() => {
    if (subjectFilter === 'ALL') return exams;
    return exams.filter((e) => (e.data?.subject || '其他') === subjectFilter);
  }, [exams, subjectFilter]);

  const filteredMistakes = useMemo(() => {
    return unresolvedMistakes.filter(
      (m) => subjectFilter === 'ALL' || m.subject === subjectFilter
    );
  }, [unresolvedMistakes, subjectFilter]);

  const filteredDecayRows = useMemo(() => {
    if (subjectFilter === 'ALL') return decayRows;
    return decayRows.filter((r) => r.subject === subjectFilter);
  }, [decayRows, subjectFilter]);

  const latestAttemptByExamId = useMemo(() => {
    const map = {};
    for (const h of history) {
      if (h.examId && !map[h.examId]) map[h.examId] = h;
    }
    return map;
  }, [history]);

  const handleExamGeneratedAndSaved = useCallback(
    async (newEntry) => {
      if (newEntry?.data) {
        setExams((prev) => [
          newEntry,
          ...prev.filter((x) => x.relativePath !== newEntry.relativePath && x.data?.id !== newEntry.data.id),
        ]);
      }
      await loadWorkspaceArenaData();
    },
    [loadWorkspaceArenaData]
  );

  // =========================================================================
  // RENDER: ACTIVE EXAM TAKING / REVIEWING SESSION
  // =========================================================================
  if (activeSession) {
    const {
      exam,
      phase,
      currentIndex,
      responses,
      flaggedIds = [],
      eliminated = {},
      secondsLeft,
      timerPaused,
      reviewFilter,
      synced,
    } = activeSession;
    const questions = exam?.questions || [];
    const currentQ = questions[currentIndex] || questions[0];
    const currentResp = currentQ ? responses[currentQ.id] || {} : {};
    const currentPassage = currentQ?.passageId
      ? (exam?.passages || []).find((p) => p.id === currentQ.passageId) || null
      : null;

    const answeredQuestions = questions.filter((q) => String(responses[q.id]?.answer || '').trim() !== '');
    const unansweredQuestions = questions.filter((q) => String(responses[q.id]?.answer || '').trim() === '');
    const untaggedQuestions = questions.filter((q) => !responses[q.id]?.confidence);
    const flaggedSet = new Set(flaggedIds);
    const answeredCount = answeredQuestions.length;
    const taggedCount = questions.length - untaggedQuestions.length;
    const progressPct = questions.length > 0 ? Math.round((answeredCount / questions.length) * 100) : 0;

    if (phase === 'taking' && currentQ) {
      const isUrgentTime = secondsLeft <= 300;
      const isWarnTime = !isUrgentTime && secondsLeft <= 600;
      const sectionInfo = (exam.sections || []).find((s) => s.id === currentQ.sectionId);
      const isFlagged = flaggedSet.has(currentQ.id);
      const currentEliminated = Array.isArray(eliminated[currentQ.id]) ? eliminated[currentQ.id] : [];
      const hasAnswer = String(currentResp.answer || '').trim() !== '';
      const needsConfidenceNudge = hasAnswer && !currentResp.confidence;
      const mathPreviewSource = formatAnswerForMathPreview(currentResp.answer);
      const shouldShowMathPreview = Boolean(
        currentResp.answer && (currentResp.answer.includes('$') || /[\\^_]/.test(currentResp.answer))
      );

      const navQuestions = questions
        .map((q, idx) => ({ q, idx }))
        .filter(({ q }) => {
          const r = responses[q.id] || {};
          const ans = String(r.answer || '').trim() !== '';
          if (navFilter === 'unanswered') return !ans;
          if (navFilter === 'flagged') return flaggedSet.has(q.id);
          if (navFilter === 'untagged') return !r.confidence;
          return true;
        });

      const jumpToNextUnanswered = () => {
        const after = questions.findIndex(
          (q, idx) => idx > currentIndex && String(responses[q.id]?.answer || '').trim() === ''
        );
        const target =
          after >= 0
            ? after
            : questions.findIndex((q) => String(responses[q.id]?.answer || '').trim() === '');
        if (target >= 0) {
          setActiveSession((prev) => (prev ? { ...prev, currentIndex: target } : prev));
        } else {
          notify('所有題目皆已填答完成！');
        }
      };

      return (
        <div className={`arena-session-shell font-scale-${fontScale}`}>
          {/* Top Sticky Glass Exam Bar */}
          <div className="arena-session-topbar is-sticky">
            <div className="arena-session-topbar-main">
              <div className="arena-session-title-group">
                <button
                  type="button"
                  className="arena-btn-ghost"
                  onClick={() => setConfirmModal('exit')}
                >
                  <ChevronLeft size={16} />
                  離開
                </button>
                <div style={{ minWidth: 0 }}>
                  <div className="arena-session-title">{exam.title}</div>
                  <div className="arena-session-meta">
                    <span>{exam.subject}</span>
                    <span>·</span>
                    <span>已答 <strong>{answeredCount}/{questions.length}</strong></span>
                    <span>·</span>
                    <span>信心 <strong>{taggedCount}/{questions.length}</strong></span>
                    {flaggedIds.length > 0 && (
                      <>
                        <span>·</span>
                        <span style={{ color: 'var(--accent-amber)', fontWeight: 700 }}>
                          旗標 {flaggedIds.length}
                        </span>
                      </>
                    )}
                  </div>
                </div>
              </div>

              <div className="arena-session-actions">
                {/* Font scale controls (kept visible on mobile) + Desktop-only Focus & Shortcuts */}
                <div className="arena-utility-group">
                  <button
                    type="button"
                    className="arena-icon-btn"
                    onClick={() =>
                      setFontScale((prev) => (prev === 'lg' ? 'md' : prev === 'md' ? 'sm' : 'sm'))
                    }
                    disabled={fontScale === 'sm'}
                    title="縮小字體"
                    aria-label="縮小字體"
                  >
                    A-
                  </button>
                  <button
                    type="button"
                    className="arena-icon-btn"
                    onClick={() =>
                      setFontScale((prev) => (prev === 'sm' ? 'md' : prev === 'md' ? 'lg' : 'lg'))
                    }
                    disabled={fontScale === 'lg'}
                    title="放大字體"
                    aria-label="放大字體"
                  >
                    A+
                  </button>
                  <button
                    type="button"
                    className={`arena-icon-btn arena-desktop-only-tools ${focusMode ? 'is-active' : ''}`}
                    onClick={() => setFocusMode((p) => !p)}
                    title={focusMode ? '顯示左側題號導覽' : '專注模式（收合題號欄，放大作答區）'}
                    aria-label={focusMode ? '退出專注模式' : '切換專注模式'}
                  >
                    {focusMode ? <Minimize2 size={14} /> : <Maximize2 size={14} />}
                  </button>
                  <button
                    type="button"
                    className={`arena-icon-btn arena-desktop-only-tools ${showShortcuts ? 'is-active' : ''}`}
                    onClick={() => setShowShortcuts((p) => !p)}
                    title="鍵盤快捷鍵說明"
                    aria-label="鍵盤快捷鍵說明"
                  >
                    <Keyboard size={14} />
                  </button>
                </div>

                <div
                  className={`arena-timer-pill ${isUrgentTime ? 'is-urgent' : isWarnTime ? 'is-warn' : ''}`}
                >
                  <Clock size={15} />
                  <span>{formatSeconds(secondsLeft)}</span>
                  <button
                    type="button"
                    className="arena-timer-toggle"
                    onClick={() =>
                      setActiveSession((prev) => (prev ? { ...prev, timerPaused: !prev.timerPaused } : prev))
                    }
                    title={timerPaused ? '繼續計時' : '暫停計時'}
                    aria-label={timerPaused ? '繼續計時' : '暫停計時'}
                  >
                    {timerPaused ? <Play size={12} /> : <Pause size={12} />}
                  </button>
                </div>

                <button
                  type="button"
                  className="arena-btn-primary"
                  onClick={() => setConfirmModal('submit')}
                >
                  <CheckCircle2 size={15} />
                  交卷批改
                </button>
              </div>
            </div>

            {/* Thin Progress Bar */}
            <div className="arena-session-progress-track" aria-label={`作答進度 ${progressPct}%`}>
              <div className="arena-session-progress-fill" style={{ width: `${progressPct}%` }} />
            </div>

            {showShortcuts && (
              <div className="arena-shortcuts-strip">
                <span><kbd>←</kbd> <kbd>→</kbd> 上／下一題</span>
                <span><kbd>A</kbd>–<kbd>E</kbd> 單選快選</span>
                <span><kbd>1</kbd> 會寫 · <kbd>2</kbd> 靠猜 · <kbd>3</kbd> 忘記</span>
                <span><kbd>F</kbd> 插旗待查</span>
                <span><kbd>S</kbd> 草稿紙</span>
                <span>右鍵選項：刪除線排除法</span>
              </div>
            )}
          </div>

          {/* Mobile Compact Navigator Toggle */}
          <div className="arena-mobile-nav-bar">
            <button
              type="button"
              className="arena-mobile-nav-trigger"
              onClick={() => setMobileNavOpen((p) => !p)}
            >
              <span>
                題號導覽 <strong>Q{currentQ.number}</strong> / {questions.length}（已答 {answeredCount}）
              </span>
              {mobileNavOpen ? <ChevronUp size={16} /> : <ChevronDown size={16} />}
            </button>
            {unansweredQuestions.length > 0 && (
              <button type="button" className="arena-btn-ghost" onClick={jumpToNextUnanswered}>
                下一未答 <ArrowRight size={13} />
              </button>
            )}
          </div>

          <div className={`arena-session-body ${focusMode ? 'is-focus' : ''}`}>
            {/* Left Navigator */}
            {!focusMode && (
              <aside className={`arena-nav-panel ${mobileNavOpen ? 'is-mobile-open' : ''}`}>
                <div className="arena-nav-header">
                  <span>題號導覽</span>
                  <span className="arena-nav-sub">
                    {answeredCount} / {questions.length} 已答
                  </span>
                </div>

                {/* Quick Filter inside Navigator */}
                <div className="arena-nav-filter-row">
                  {[
                    { id: 'all', label: '全', count: questions.length },
                    { id: 'unanswered', label: '未答', count: unansweredQuestions.length },
                    { id: 'flagged', label: '旗', count: flaggedIds.length },
                    { id: 'untagged', label: '無標', count: untaggedQuestions.length },
                  ].map((f) => (
                    <button
                      key={f.id}
                      type="button"
                      className={`arena-nav-filter-btn ${navFilter === f.id ? 'active' : ''}`}
                      onClick={() => setNavFilter(f.id)}
                    >
                      {f.label}
                      {f.count > 0 && <small>{f.count}</small>}
                    </button>
                  ))}
                </div>

                <div className="arena-nav-grid">
                  {navQuestions.length === 0 ? (
                    <div className="arena-nav-empty">此篩選目前無題目</div>
                  ) : (
                    navQuestions.map(({ q, idx }) => {
                      const r = responses[q.id] || {};
                      const hasAns = String(r.answer || '').trim() !== '';
                      const confClass = r.confidence ? `conf-${r.confidence}` : '';
                      const flagged = flaggedSet.has(q.id);
                      return (
                        <button
                          key={q.id}
                          type="button"
                          className={`arena-nav-dot ${idx === currentIndex ? 'is-current' : ''} ${hasAns ? 'is-answered' : ''} ${confClass} ${flagged ? 'is-flagged' : ''}`}
                          onClick={() => {
                            setActiveSession((prev) => (prev ? { ...prev, currentIndex: idx } : prev));
                            setMobileNavOpen(false);
                          }}
                          title={`第 ${q.number} 題${flagged ? '（已插旗複查）' : ''}${q.isSpacedRecall ? '（間隔複習回馬槍）' : ''}`}
                        >
                          <span>{q.number}</span>
                          {q.isSpacedRecall && <span className="arena-recall-pip" />}
                          {flagged && <span className="arena-flag-pip" />}
                        </button>
                      );
                    })
                  )}
                </div>

                {unansweredQuestions.length > 0 && (
                  <button
                    type="button"
                    className="arena-btn-secondary"
                    style={{ width: '100%', justifyContent: 'center', fontSize: '0.78rem', padding: '6px 10px' }}
                    onClick={jumpToNextUnanswered}
                  >
                    跳至下一題未答 ({unansweredQuestions.length})
                  </button>
                )}

                <div className="arena-nav-legend">
                  <div><span className="legend-dot conf-confident" /> 會寫</div>
                  <div><span className="legend-dot conf-guessed" /> 靠猜</div>
                  <div><span className="legend-dot conf-forgot" /> 忘記公式</div>
                  <div><span className="legend-dot is-flag" /> 插旗複查</div>
                  <div><span className="legend-dot is-recall" /> 間隔回馬槍</div>
                </div>

                <div className="arena-no-hint-box">
                  <ShieldAlert size={14} style={{ flexShrink: 0, marginTop: 2 }} />
                  <span>實戰盲測模式：已鎖定解答與提示，進度自動暫存於本機。</span>
                </div>
              </aside>
            )}

            {/* Right Main Question Stage */}
            <div className={`arena-question-stage ${currentPassage ? 'has-passage' : ''}`}>
              {currentPassage && (
                <div className="arena-passage-pane">
                  <div className="arena-passage-title">
                    <BookOpen size={15} />
                    <span>{currentPassage.title}</span>
                  </div>
                  <MarkdownBlock content={currentPassage.content} />
                </div>
              )}

              <div className="arena-question-pane">
                {sectionInfo && (
                  <div className="arena-section-banner">
                    <strong>{sectionInfo.title}</strong>
                    {sectionInfo.description && <span>{sectionInfo.description}</span>}
                  </div>
                )}

                <div className="arena-q-header">
                  <div className="arena-q-badges">
                    <span className="arena-q-num">Q{currentQ.number}</span>
                    <span className="arena-chip">
                      {currentQ.type === 'mcq' ? '單選題' : currentQ.type === 'fill' ? '填充題' : '計算／證明題'}
                    </span>
                    <span className="arena-chip">{currentQ.points} 分</span>
                    {currentQ.chapter && <span className="arena-chip muted">{currentQ.chapter}</span>}
                    {currentQ.isSpacedRecall && (
                      <span className="arena-chip recall">
                        <RotateCcw size={11} /> 間隔複習回馬槍
                      </span>
                    )}
                  </div>

                  <div className="arena-q-tools">
                    <button
                      type="button"
                      className={`arena-tool-chip ${scratchpadOpen || currentResp.scratchpad ? 'is-active' : ''}`}
                      onClick={() => setScratchpadOpen((p) => !p)}
                      title="開啟或收合本題草稿驗算區 (快捷鍵 S)"
                    >
                      <PenTool size={13} />
                      <span>草稿{currentResp.scratchpad ? ' (有筆記)' : ''}</span>
                    </button>
                    <button
                      type="button"
                      className={`arena-tool-chip is-flag-btn ${isFlagged ? 'is-flagged' : ''}`}
                      onClick={() => toggleFlagQuestion(currentQ.id)}
                      title="插旗標記待交卷前複查 (快捷鍵 F)"
                    >
                      <Flag size={13} />
                      <span>{isFlagged ? '已插旗' : '插旗複查'}</span>
                    </button>
                  </div>
                </div>

                <div className="arena-q-prompt">
                  <MarkdownBlock content={currentQ.prompt} />
                </div>

                {/* Answer Input Area */}
                {currentQ.type === 'mcq' ? (
                  <div className="arena-mcq-list" role="radiogroup" aria-label={`第 ${currentQ.number} 題選項`}>
                    {(currentQ.options || []).map((opt) => {
                      const selected = currentResp.answer === opt.key;
                      const isElim = currentEliminated.includes(opt.key);
                      return (
                        <div
                          key={opt.key}
                          className={`arena-mcq-option-wrap ${selected ? 'is-selected' : ''} ${isElim ? 'is-eliminated' : ''}`}
                          onContextMenu={(e) => {
                            e.preventDefault();
                            toggleEliminateOption(currentQ.id, opt.key);
                          }}
                        >
                          <button
                            type="button"
                            role="radio"
                            aria-checked={selected}
                            className="arena-mcq-option-main"
                            onClick={() => handleSelectMcqOption(currentQ.id, opt.key)}
                          >
                            <span className="arena-mcq-key">{opt.key}</span>
                            <div className="arena-mcq-text">
                              <MarkdownBlock content={opt.text} />
                            </div>
                            {selected && (
                              <span className="arena-mcq-selected-check" aria-hidden="true">
                                <Check size={15} />
                              </span>
                            )}
                          </button>
                          <button
                            type="button"
                            className={`arena-mcq-elim-btn ${isElim ? 'active' : ''}`}
                            onClick={() => toggleEliminateOption(currentQ.id, opt.key)}
                            title={isElim ? '取消排除' : '刪除線排除此選項（亦可在選項上按右鍵）'}
                            aria-label={isElim ? `取消排除選項 ${opt.key}` : `排除選項 ${opt.key}`}
                          >
                            <EyeOff size={14} />
                          </button>
                        </div>
                      );
                    })}
                  </div>
                ) : (
                  <div className="arena-text-answer-box">
                    <div className="arena-input-header">
                      <label className="arena-input-label" htmlFor={`arena-ans-${currentQ.id}`}>
                        {currentQ.type === 'fill'
                          ? '最終精簡答案（支援直接輸入 LaTeX 如 \\frac{27}{20} 或純文字 27/20）'
                          : '輸入你的最終答案與關鍵推導步驟（交卷後與標準詳解並列自評）'}
                      </label>
                    </div>

                    {/* Math Quick-Insert Toolbar */}
                    <div className="arena-math-toolbar" aria-label="數學符號快捷輸入列">
                      {MATH_SNIPPETS.map((snip) => (
                        <button
                          key={snip.label}
                          type="button"
                          className="arena-math-chip"
                          title={snip.title}
                          onClick={() => insertMathSnippet(currentQ.id, snip)}
                        >
                          {snip.label}
                        </button>
                      ))}
                    </div>

                    <textarea
                      id={`arena-ans-${currentQ.id}`}
                      ref={answerTextareaRef}
                      className={`arena-answer-textarea ${currentQ.type === 'calculation' ? 'is-tall' : ''}`}
                      value={currentResp.answer || ''}
                      onChange={(e) => updateQuestionResponse(currentQ.id, { answer: e.target.value })}
                      placeholder={
                        currentQ.type === 'fill'
                          ? '例：y = 4x - 4, y = -2x - 1 或 \\frac{27}{20} 或 [e^{-3}, e^3)'
                          : '記錄你的變數代換、臨界點分析、邊界條件與最終結果...'
                      }
                    />

                    {shouldShowMathPreview && (
                      <div className="arena-math-preview">
                        <div className="arena-preview-tag">LaTeX 即時渲染預覽</div>
                        <MarkdownBlock content={mathPreviewSource} />
                      </div>
                    )}
                  </div>
                )}

                {/* Collapsible Scratchpad */}
                {scratchpadOpen && (
                  <div className="arena-scratchpad-box">
                    <div className="arena-scratchpad-head">
                      <span><PenTool size={13} /> 本題草稿與驗算區（不計入答案欄，復盤時可對照）</span>
                      <button
                        type="button"
                        className="arena-btn-ghost"
                        style={{ padding: '2px 8px', fontSize: '0.74rem' }}
                        onClick={() => setScratchpadOpen(false)}
                      >
                        收合
                      </button>
                    </div>
                    <textarea
                      className="arena-scratchpad-textarea"
                      value={currentResp.scratchpad || ''}
                      onChange={(e) => updateQuestionResponse(currentQ.id, { scratchpad: e.target.value })}
                      placeholder="隨手記錄變數代換、界線檢查、指標追蹤值或單字刪去理由..."
                    />
                  </div>
                )}

                {/* Confidence Tagging Cards */}
                <div className={`arena-confidence-bar ${needsConfidenceNudge ? 'needs-nudge' : ''}`}>
                  <div className="arena-confidence-title">
                    <Brain size={15} />
                    <span>
                      作答信心標記
                      {needsConfidenceNudge && <em className="arena-nudge-pill">請標記此題把握度</em>}
                    </span>
                  </div>
                  <div className="arena-confidence-buttons">
                    {CONFIDENCE_OPTIONS.map((opt, idx) => {
                      const active = currentResp.confidence === opt.id;
                      return (
                        <button
                          key={opt.id}
                          type="button"
                          className={`arena-conf-btn tone-${opt.tone} ${active ? 'is-active' : ''}`}
                          onClick={() => updateQuestionResponse(currentQ.id, { confidence: opt.id })}
                        >
                          {opt.id === 'confident' && <Check size={14} />}
                          {opt.id === 'guessed' && <HelpCircle size={14} />}
                          {opt.id === 'forgot' && <AlertTriangle size={14} />}
                          <span>{opt.label}</span>
                          <kbd className="arena-conf-kbd">{idx + 1}</kbd>
                        </button>
                      );
                    })}
                  </div>
                </div>

                {/* Prev / Next Controls */}
                <div className="arena-stage-footer">
                  <button
                    type="button"
                    className="arena-btn-secondary"
                    disabled={currentIndex === 0}
                    onClick={() =>
                      setActiveSession((prev) =>
                        prev ? { ...prev, currentIndex: Math.max(0, prev.currentIndex - 1) } : prev
                      )
                    }
                  >
                    <ChevronLeft size={16} /> 上一題
                  </button>

                  <div className="arena-footer-progress-text">
                    第 <strong>{currentIndex + 1}</strong> / {questions.length} 題
                  </div>

                  {currentIndex < questions.length - 1 ? (
                    <button
                      type="button"
                      className="arena-btn-primary"
                      onClick={() =>
                        setActiveSession((prev) =>
                          prev
                            ? { ...prev, currentIndex: Math.min(questions.length - 1, prev.currentIndex + 1) }
                            : prev
                        )
                      }
                    >
                      下一題 <ChevronRight size={16} />
                    </button>
                  ) : (
                    <button
                      type="button"
                      className="arena-btn-primary"
                      onClick={() => setConfirmModal('submit')}
                    >
                      <CheckCircle2 size={16} /> 檢視並交卷
                    </button>
                  )}
                </div>
              </div>
            </div>
          </div>

          {/* Custom In-App Exit / Submit Confirm Modals */}
          {confirmModal === 'exit' && (
            <div className="arena-modal-backdrop" onClick={() => setConfirmModal(null)}>
              <div
                ref={confirmModalRef}
                role="dialog"
                aria-modal="true"
                aria-label="離開本次考場確認"
                tabIndex={-1}
                className="arena-confirm-modal"
                onClick={(e) => e.stopPropagation()}
              >
                <div className="arena-confirm-head">
                  <h3>離開本次考場？</h3>
                  <button type="button" className="arena-icon-btn" onClick={() => setConfirmModal(null)} aria-label="關閉視窗">
                    <X size={16} />
                  </button>
                </div>
                <p className="arena-confirm-desc">
                  目前已作答 <strong>{answeredCount} / {questions.length}</strong> 題（剩餘時間 {formatSeconds(secondsLeft)}）。你可以暫存進度稍後回來續寫，或直接放棄本次進度。
                </p>
                <div className="arena-confirm-actions">
                  <button type="button" className="arena-btn-ghost" onClick={() => setConfirmModal(null)}>
                    繼續作答
                  </button>
                  <button
                    type="button"
                    className="arena-btn-danger-ghost"
                    onClick={() => {
                      if (exam?.id) clearDraftForExam(exam.id, { immediateCloud: true });
                      setConfirmModal(null);
                      setActiveSession(null);
                      notify('已放棄本次未交卷進度');
                    }}
                  >
                    放棄進度離開
                  </button>
                  <button
                    type="button"
                    className="arena-btn-primary"
                    onClick={() => {
                      saveDraftForSession(activeSession, { immediateCloud: true, promptUnlock: true });
                      setConfirmModal(null);
                      setActiveSession(null);
                      notify('已暫存並同步作答進度，可跨裝置繼續作答');
                    }}
                  >
                    <Save size={14} /> 暫存並離開
                  </button>
                </div>
              </div>
            </div>
          )}

          {confirmModal === 'submit' && (
            <div className="arena-modal-backdrop" onClick={() => setConfirmModal(null)}>
              <div
                ref={confirmModalRef}
                role="dialog"
                aria-modal="true"
                aria-label="交卷前作答總覽確認"
                tabIndex={-1}
                className="arena-confirm-modal is-wide"
                onClick={(e) => e.stopPropagation()}
              >
                <div className="arena-confirm-head">
                  <h3>交卷前作答總覽確認</h3>
                  <button type="button" className="arena-icon-btn" onClick={() => setConfirmModal(null)} aria-label="關閉視窗">
                    <X size={16} />
                  </button>
                </div>

                <div className="arena-submit-stat-grid">
                  <div className="arena-submit-stat tone-emerald">
                    <span>已作答</span>
                    <strong>{answeredCount} / {questions.length}</strong>
                  </div>
                  <div className={`arena-submit-stat ${unansweredQuestions.length > 0 ? 'tone-danger' : ''}`}>
                    <span>未作答</span>
                    <strong>{unansweredQuestions.length}</strong>
                  </div>
                  <div className={`arena-submit-stat ${untaggedQuestions.length > 0 ? 'tone-amber' : ''}`}>
                    <span>未標信心</span>
                    <strong>{untaggedQuestions.length}</strong>
                  </div>
                  <div className={`arena-submit-stat ${flaggedIds.length > 0 ? 'tone-purple' : ''}`}>
                    <span>已插旗複查</span>
                    <strong>{flaggedIds.length}</strong>
                  </div>
                </div>

                {unansweredQuestions.length > 0 && (
                  <div className="arena-submit-jump-block">
                    <div className="arena-submit-jump-label">尚未填答題號（點擊直接跳轉補寫）：</div>
                    <div className="arena-submit-jump-chips">
                      {unansweredQuestions.map((q) => {
                        const idx = questions.findIndex((item) => item.id === q.id);
                        return (
                          <button
                            key={q.id}
                            type="button"
                            className="arena-jump-chip is-danger"
                            onClick={() => {
                              setActiveSession((p) => (p ? { ...p, currentIndex: idx } : p));
                              setConfirmModal(null);
                            }}
                          >
                            Q{q.number}
                          </button>
                        );
                      })}
                    </div>
                  </div>
                )}

                {flaggedIds.length > 0 && (
                  <div className="arena-submit-jump-block">
                    <div className="arena-submit-jump-label">已插旗待複查題號：</div>
                    <div className="arena-submit-jump-chips">
                      {flaggedIds.map((fid) => {
                        const idx = questions.findIndex((item) => item.id === fid);
                        const q = questions[idx];
                        if (!q) return null;
                        return (
                          <button
                            key={fid}
                            type="button"
                            className="arena-jump-chip is-amber"
                            onClick={() => {
                              setActiveSession((p) => (p ? { ...p, currentIndex: idx } : p));
                              setConfirmModal(null);
                            }}
                          >
                            Q{q.number}
                          </button>
                        );
                      })}
                    </div>
                  </div>
                )}

                <div className="arena-confirm-actions">
                  <button type="button" className="arena-btn-secondary" onClick={() => setConfirmModal(null)}>
                    返回檢查
                  </button>
                  <button type="button" className="arena-btn-primary" onClick={handleSubmitExam}>
                    <CheckCircle2 size={15} /> 確認交卷並解鎖詳解
                  </button>
                </div>
              </div>
            </div>
          )}
        </div>
      );
    }

    // =========================================================================
    // REVIEWING & HISTORY DETAIL PHASE
    // =========================================================================
    const isHistoryDetail = phase === 'history_detail';
    const detailLevel = activeSession.detailLevel || 'full';
    const attemptMeta = activeSession.attemptMeta || null;
    const chapterFilter = activeSession.chapterFilter || 'ALL';
    const unrecordedSet = new Set(activeSession.unrecordedQuestionIds || []);
    const canShowSelfGradeControls = !isHistoryDetail || Boolean(activeSession.isEditingGrades);
    const hasManualQuestions = questions.some((q) => q.type !== 'mcq' && !unrecordedSet.has(q.id));
    const useRecordedSummaryMetrics =
      isHistoryDetail &&
      Boolean(attemptMeta) &&
      !activeSession.isEditingGrades &&
      detailLevel !== 'full';

    const displayTitle = exam?.title || attemptMeta?.examTitle || '未命名試卷';
    const displaySubject = exam?.subject || attemptMeta?.subject || '其他';
    const displayMode = exam?.mode || attemptMeta?.mode || 'mock';
    const displayEarned = useRecordedSummaryMetrics
      ? Number(attemptMeta.earnedPoints ?? 0)
      : Number(currentGrade?.earnedPoints ?? 0);
    const displayMax = useRecordedSummaryMetrics
      ? Number(attemptMeta.maxPoints ?? 0)
      : Number(currentGrade?.maxPoints ?? 0);
    const displayPercentage = useRecordedSummaryMetrics
      ? Number(attemptMeta.percentage ?? 0)
      : Number(currentGrade?.percentage ?? 0);
    const displayConfidentCorrect = useRecordedSummaryMetrics
      ? Number(attemptMeta.confidentCorrect ?? 0)
      : Number(currentGrade?.confidenceStats?.confidentCorrect ?? 0);
    const displayGuessedCorrect = useRecordedSummaryMetrics
      ? Number(attemptMeta.guessedCorrect ?? 0)
      : Number(currentGrade?.confidenceStats?.guessedCorrect ?? 0);
    const displayWrongCount = useRecordedSummaryMetrics
      ? Number(attemptMeta.wrongCount ?? 0)
      : Number(currentGrade?.wrongCount ?? 0);
    const displayForgotCount = useRecordedSummaryMetrics
      ? Number(attemptMeta.forgotCount ?? 0)
      : Number(currentGrade?.confidenceStats?.forgotCount ?? 0);
    const displayBlindSpotCount = useRecordedSummaryMetrics
      ? Number(attemptMeta.blindSpotCount ?? 0)
      : Number(currentGrade?.blindSpotQuestions?.length ?? 0);
    const displayPendingCount = useRecordedSummaryMetrics
      ? Number(attemptMeta.pendingCount ?? 0)
      : Number(currentGrade?.pendingCount ?? 0);

    const getEffectiveQuestionGrade = (q) => {
      if (unrecordedSet.has(q.id)) {
        return {
          status: 'unrecorded',
          earnedPoints: Number(q.points || 0),
          maxPoints: Number(q.points || 0),
          needsManualGrade: false,
          isBlindSpot: false,
          confidence: null,
        };
      }
      return (
        currentGrade?.perQuestion?.[q.id] || {
          status: 'pending',
          earnedPoints: 0,
          maxPoints: Number(q.points || 0),
          needsManualGrade: q.type !== 'mcq',
          isBlindSpot: false,
          confidence: null,
        }
      );
    };

    const blindSpotQuestionObjs = questions.filter((q) => getEffectiveQuestionGrade(q).isBlindSpot);
    const wrongOrPartialCount = questions.filter((q) => {
      const st = getEffectiveQuestionGrade(q).status;
      return st === 'wrong' || st === 'partial';
    }).length;
    const correctQuestionCount = questions.filter(
      (q) => getEffectiveQuestionGrade(q).status === 'correct'
    ).length;

    const chapterBreakdown = exam
      ? computeChapterBreakdown(exam, responses, activeSession.unrecordedQuestionIds || [])
      : [];

    const visibleReviewQuestions = questions.filter((q) => {
      if (chapterFilter !== 'ALL' && (String(q.chapter || '未分類').trim() || '未分類') !== chapterFilter) {
        return false;
      }
      const g = getEffectiveQuestionGrade(q);
      if (reviewFilter === 'blindspots') return Boolean(g.isBlindSpot);
      if (reviewFilter === 'wrong') return g.status === 'wrong' || g.status === 'partial';
      if (reviewFilter === 'correct') return g.status === 'correct';
      if (reviewFilter === 'flagged') return flaggedSet.has(q.id);
      if (reviewFilter === 'pending') return Boolean(g.needsManualGrade);
      if (reviewFilter === 'unrecorded') return g.status === 'unrecorded';
      return true;
    });

    const subjectMeta = SUBJECT_CONFIG[displaySubject];
    const weightedContrib = subjectMeta
      ? Math.round(displayPercentage * subjectMeta.weight * 10) / 10
      : null;
    const targetScore = Number(exam?.targetScore || 90);
    const hitTarget = displayPercentage >= targetScore;

    const scrollToReviewQuestion = (qId) => {
      if (reviewFilter !== 'all' || chapterFilter !== 'ALL') {
        setActiveSession((p) => (p ? { ...p, reviewFilter: 'all', chapterFilter: 'ALL' } : p));
      }
      window.requestAnimationFrame(() => {
        const el = document.getElementById(`arena-review-q-${qId}`);
        if (el) el.scrollIntoView({ behavior: 'smooth', block: 'start' });
      });
    };

    const handleExitReviewOrDetail = () => {
      if (!isHistoryDetail && !synced && currentGrade) {
        saveReviewSnapshot(activeSession, { immediateCloud: true });
        notify(
          currentGrade.pendingCount > 0
            ? `已保留作答紀錄與待自評進度（尚有 ${currentGrade.pendingCount} 題），可隨時繼續自評`
            : '已保留作答紀錄與復盤進度'
        );
      }
      if (activeSession.returnTab) {
        setSubTab(activeSession.returnTab);
      }
      setActiveSession(null);
    };

    const attemptTimeStr = formatAttemptTime(attemptMeta?.timestamp);

    return (
      <div className="arena-review-shell">
        <div className="arena-session-topbar is-sticky">
          <div className="arena-session-topbar-main">
            <div className="arena-session-title-group">
              <button
                type="button"
                className="arena-btn-ghost"
                onClick={handleExitReviewOrDetail}
              >
                <ChevronLeft size={16} />
                {activeSession.returnTab === 'history' ? '返回作答紀錄' : '返回戰情室'}
              </button>
              <div style={{ minWidth: 0 }}>
                <div className="arena-session-title">
                  {isHistoryDetail ? `作答詳情：${displayTitle}` : `批改與復盤：${displayTitle}`}
                </div>
                <div className="arena-session-meta">
                  {attemptMeta?.date && (
                    <>
                      <span>{attemptMeta.date}{attemptTimeStr ? ` ${attemptTimeStr}` : ''}</span>
                      <span>·</span>
                    </>
                  )}
                  <span>{displaySubject}</span>
                  <span>·</span>
                  <span>{MODE_LABELS[displayMode] || displayMode}</span>
                  <span>·</span>
                  <span>耗時 {formatSeconds(activeSession.elapsedSeconds)}</span>
                  <span>·</span>
                  <span>目標 {targetScore} 分</span>
                  <span>·</span>
                  <span style={{ color: hitTarget ? 'var(--accent-emerald)' : 'var(--accent-amber)', fontWeight: 700 }}>
                    {hitTarget ? '達標' : `距目標差 ${Math.round((targetScore - displayPercentage) * 10) / 10}%`}
                  </span>
                </div>
              </div>
            </div>

            <div className="arena-session-actions">
              {isHistoryDetail ? (
                <>
                  {detailLevel === 'full' && hasManualQuestions && (
                    <button
                      type="button"
                      className={`arena-btn-secondary ${activeSession.isEditingGrades ? 'is-active' : ''}`}
                      onClick={() =>
                        setActiveSession((prev) => {
                          if (!prev) return prev;
                          if (prev.isEditingGrades) {
                            return {
                              ...prev,
                              isEditingGrades: false,
                              hasUnsavedEdits: false,
                              responses: prev.originalResponses || prev.responses,
                            };
                          }
                          return { ...prev, isEditingGrades: true };
                        })
                      }
                    >
                      <PenTool size={14} /> {activeSession.isEditingGrades ? '取消調整' : '調整自評'}
                    </button>
                  )}

                  {activeSession.isEditingGrades && activeSession.hasUnsavedEdits && (
                    <button
                      type="button"
                      className="arena-btn-primary"
                      disabled={isSyncingResults}
                      onClick={handleSyncReviewToWorkspace}
                    >
                      <Save size={14} /> {isSyncingResults ? '儲存中...' : '儲存修正評分'}
                    </button>
                  )}

                  {blindSpotQuestionObjs.length > 0 && exam && (
                    <button
                      type="button"
                      className="arena-btn-secondary"
                      onClick={() => startAttemptBlindspotRetry(exam, blindSpotQuestionObjs)}
                      title="僅針對本次作答紀錄中的錯題、部分對、靠猜或忘記公式題目開一輪定向重測"
                    >
                      <Flame size={14} /> 重練本次盲區 ({blindSpotQuestionObjs.length})
                    </button>
                  )}

                  {activeSession.hasFullExam && exam && (
                    <button
                      type="button"
                      className="arena-btn-primary"
                      onClick={() => setConfirmModal('retake')}
                    >
                      <RotateCcw size={14} /> 重寫本卷
                    </button>
                  )}

                  {exam?.sourceMarkdown && (
                    <button
                      type="button"
                      className="arena-btn-ghost"
                      onClick={() =>
                        onPreviewFile?.({
                          title: `${exam.title}（原卷 Markdown）`,
                          path: exam.sourceMarkdown,
                          format: 'md',
                        })
                      }
                    >
                      <FileText size={14} /> 原卷 MD
                    </button>
                  )}
                </>
              ) : (
                <>
                  {blindSpotQuestionObjs.length > 0 && exam && (
                    <button
                      type="button"
                      className="arena-btn-secondary"
                      onClick={() => startAttemptBlindspotRetry(exam, blindSpotQuestionObjs)}
                    >
                      <Flame size={14} /> 重練盲區 ({blindSpotQuestionObjs.length})
                    </button>
                  )}
                  <button
                    type="button"
                    className="arena-btn-secondary"
                    onClick={() => setConfirmModal('retake')}
                  >
                    <RotateCcw size={14} /> 重寫本卷
                  </button>
                  <button
                    type="button"
                    className={`arena-btn-primary ${synced ? 'is-synced' : ''}`}
                    disabled={isSyncingResults}
                    title={
                      displayPendingCount > 0
                        ? `立即保存目前得分與已評題目（尚有 ${displayPendingCount} 題可日後跨裝置續評）`
                        : '儲存成績、更新錯題本並回寫 Learning_Status.md 與閃卡庫'
                    }
                    onClick={handleSyncReviewToWorkspace}
                  >
                    <Save size={15} />
                    {isSyncingResults
                      ? '同步寫回中...'
                      : synced
                        ? '已同步至狀態表與閃卡庫'
                        : displayPendingCount > 0
                          ? `儲存紀錄（待自評 ${displayPendingCount} 題，可續評）`
                          : '儲存並同步寫回狀態表＋閃卡'}
                  </button>
                </>
              )}
            </div>
          </div>

          {/* Review Quick Jump Strip */}
          {questions.length > 0 && (
            <div className="arena-review-jump-strip">
              {questions.map((q) => {
                const g = getEffectiveQuestionGrade(q);
                const isFlagged = flaggedSet.has(q.id);
                const statusLabel =
                  g.status === 'correct'
                    ? '正確'
                    : g.status === 'partial'
                      ? '部分對'
                      : g.status === 'wrong'
                        ? '錯誤'
                        : g.status === 'unrecorded'
                          ? '未列入盲區（舊版未詳記）'
                          : '待自評';
                return (
                  <button
                    key={q.id}
                    type="button"
                    className={`arena-review-dot status-${g.status} ${g.isBlindSpot ? 'is-blind' : ''} ${isFlagged ? 'is-flagged' : ''}`}
                    onClick={() => scrollToReviewQuestion(q.id)}
                    title={`跳至 Q${q.number}（${statusLabel}${isFlagged ? ' · 已插旗' : ''}）`}
                  >
                    {q.number}
                  </button>
                );
              })}
            </div>
          )}
        </div>

        {/* Score Summary Strip */}
        <div className="arena-review-summary">
          <div className="arena-score-hero">
            <div className="arena-score-big">
              {displayEarned}
              <span className="arena-score-max"> / {displayMax}</span>
            </div>
            <div className="arena-score-sub">
              得分率 <strong>{displayPercentage}%</strong>
              {weightedContrib !== null && (
                <span>（清大資工加權貢獻 {weightedContrib} / {subjectMeta.weight * 100}）</span>
              )}
            </div>
          </div>

          <div className="arena-stat-pills">
            <div className="arena-stat-pill tone-emerald">
              <span>會寫且對</span>
              <strong>{displayConfidentCorrect}</strong>
            </div>
            <div className="arena-stat-pill tone-amber">
              <span>靠猜答對（列入盲區）</span>
              <strong>{displayGuessedCorrect}</strong>
            </div>
            <div className="arena-stat-pill tone-danger">
              <span>錯誤 / 忘記公式</span>
              <strong>{displayWrongCount} / {displayForgotCount}</strong>
            </div>
            <div className="arena-stat-pill tone-primary">
              <span>本回盲區總數</span>
              <strong>{displayBlindSpotCount}</strong>
            </div>
          </div>
        </div>

        {/* Honest banners for legacy / reconstructed records */}
        {isHistoryDetail && detailLevel === 'legacy_reconstructed_full' && (
          <div className="arena-detail-info-banner">
            <History size={16} style={{ flexShrink: 0 }} />
            <span>
              此筆為舊版格式紀錄：已從試卷原檔載入全部 <strong>{questions.length} 題</strong>，並從錯題本還原當時列入盲區的 <strong>{activeSession.recoveredMistakeCount} 題</strong> 逐題作答；其餘 <strong>{unrecordedSet.size} 題</strong> 當時未列入盲區，舊版未保存逐題選項。新版交卷後將自動保存所有題目的完整作答、信心標記與草稿。
            </span>
          </div>
        )}

        {isHistoryDetail && detailLevel === 'legacy_reconstructed_mistakes' && (
          <div className="arena-detail-info-banner">
            <History size={16} style={{ flexShrink: 0 }} />
            <span>
              此筆為舊版題庫抽題紀錄（當時共 <strong>{activeSession.totalExpectedQuestions} 題</strong>）：舊版尚未保存完整抽題快照，已從錯題本為你還原當時列入盲區的 <strong>{activeSession.recoveredMistakeCount} 題</strong> 詳細作答、標準答案與詳解。新版交卷後將完整保存全部抽題與作答紀錄。
            </span>
          </div>
        )}

        {isHistoryDetail && detailLevel === 'question_summaries' && (
          <div className="arena-detail-info-banner">
            <AlertTriangle size={16} style={{ flexShrink: 0 }} />
            <span>
              此卷原始 `.exam.json` 目前未在本裝置載入，以下顯示已完整保存的逐題作答、標準答案與得分摘要；若要看完整題幹與詳解，可回戰情室點擊「重新掃描」。
            </span>
          </div>
        )}

        {!isHistoryDetail && displayPendingCount > 0 && (
          <div className="arena-pending-banner">
            <AlertTriangle size={16} style={{ flexShrink: 0 }} />
            <span>
              本卷尚有 <strong>{displayPendingCount} 題</strong> 填充／計算題尚未自評。作答紀錄<strong>已自動保留並跨平台同步</strong>，你可先點右上角「儲存紀錄」或直接返回，日後隨時從「作答紀錄」繼續自評。
            </span>
          </div>
        )}

        {/* Chapter Mastery Breakdown */}
        {chapterBreakdown.length > 1 && (
          <div className="arena-chapter-breakdown">
            <div className="arena-chapter-breakdown-head">
              <span><BarChart3 size={14} /> 各章節表現分佈（點擊章節可快速篩選題目）</span>
              {chapterFilter !== 'ALL' && (
                <button
                  type="button"
                  className="arena-btn-ghost"
                  style={{ padding: '2px 8px', fontSize: '0.75rem' }}
                  onClick={() => setActiveSession((p) => (p ? { ...p, chapterFilter: 'ALL' } : p))}
                >
                  顯示全部章節 <X size={12} />
                </button>
              )}
            </div>
            <div className="arena-chapter-grid">
              {chapterBreakdown.map((cb) => {
                const isActive = chapterFilter === cb.chapter;
                const tone =
                  cb.blindSpots === 0 && cb.wrong === 0 && cb.partial === 0
                    ? 'emerald'
                    : cb.accuracyPct !== null && cb.accuracyPct >= 70
                      ? 'amber'
                      : 'danger';
                return (
                  <button
                    key={cb.chapter}
                    type="button"
                    className={`arena-chapter-chip tone-${tone} ${isActive ? 'is-active' : ''}`}
                    onClick={() =>
                      setActiveSession((p) =>
                        p
                          ? { ...p, chapterFilter: p.chapterFilter === cb.chapter ? 'ALL' : cb.chapter }
                          : p
                      )
                    }
                  >
                    <div className="arena-chapter-chip-top">
                      <span className="arena-chapter-name">{cb.chapter}</span>
                      <span className="arena-chapter-score">
                        {cb.accuracyPct !== null ? `${cb.accuracyPct}%` : `${cb.total} 題`}
                      </span>
                    </div>
                    <div className="arena-chapter-chip-meta">
                      <span>對 {cb.correct} · 錯 {cb.wrong + cb.partial}</span>
                      {cb.blindSpots > 0 && <span className="is-blind">盲區 {cb.blindSpots}</span>}
                      {cb.unrecorded > 0 && <span>未詳記 {cb.unrecorded}</span>}
                    </div>
                  </button>
                );
              })}
            </div>
          </div>
        )}

        {/* Summary-only fallback when an ultra-legacy record has no exam and no mistakes */}
        {questions.length === 0 ? (
          <div className="arena-empty-card">
            <History size={28} />
            <h3>此筆為舊版摘要紀錄，無保存逐題作答資料</h3>
            <p>
              舊版系統在同步完成後僅保留總分與統計摘要，且此卷原檔或對應錯題已不存在。之後每次交卷皆會完整保存你的逐題作答、信心標記、草稿與題目快照。
            </p>
          </div>
        ) : (
          <>
            {/* Filter Bar */}
            <div className="arena-filter-row">
              <button
                type="button"
                className={`arena-filter-pill ${reviewFilter === 'all' ? 'active' : ''}`}
                onClick={() => setActiveSession((p) => (p ? { ...p, reviewFilter: 'all' } : p))}
              >
                全部題目 ({questions.length})
              </button>
              <button
                type="button"
                className={`arena-filter-pill ${reviewFilter === 'blindspots' ? 'active' : ''}`}
                onClick={() => setActiveSession((p) => (p ? { ...p, reviewFilter: 'blindspots' } : p))}
              >
                盲區：錯題＋靠猜＋遺忘 ({blindSpotQuestionObjs.length})
              </button>
              <button
                type="button"
                className={`arena-filter-pill ${reviewFilter === 'wrong' ? 'active' : ''}`}
                onClick={() => setActiveSession((p) => (p ? { ...p, reviewFilter: 'wrong' } : p))}
              >
                答錯／部分對 ({wrongOrPartialCount})
              </button>
              <button
                type="button"
                className={`arena-filter-pill ${reviewFilter === 'correct' ? 'active' : ''}`}
                onClick={() => setActiveSession((p) => (p ? { ...p, reviewFilter: 'correct' } : p))}
              >
                答對 ({correctQuestionCount})
              </button>
              {flaggedIds.length > 0 && (
                <button
                  type="button"
                  className={`arena-filter-pill ${reviewFilter === 'flagged' ? 'active' : ''}`}
                  onClick={() => setActiveSession((p) => (p ? { ...p, reviewFilter: 'flagged' } : p))}
                >
                  已插旗 ({flaggedIds.length})
                </button>
              )}
              {displayPendingCount > 0 && (
                <button
                  type="button"
                  className={`arena-filter-pill urgent ${reviewFilter === 'pending' ? 'active' : ''}`}
                  onClick={() => setActiveSession((p) => (p ? { ...p, reviewFilter: 'pending' } : p))}
                >
                  待自評題目 ({displayPendingCount})
                </button>
              )}
              {unrecordedSet.size > 0 && (
                <button
                  type="button"
                  className={`arena-filter-pill ${reviewFilter === 'unrecorded' ? 'active' : ''}`}
                  onClick={() => setActiveSession((p) => (p ? { ...p, reviewFilter: 'unrecorded' } : p))}
                >
                  舊版未詳記 ({unrecordedSet.size})
                </button>
              )}
            </div>

            {/* Review Question Cards */}
            {visibleReviewQuestions.length === 0 ? (
              <div className="arena-empty-card">
                <Filter size={24} />
                <h3>目前篩選條件下無符合題目</h3>
                <p>可以切換上方狀態或章節篩選條件檢視其他題目。</p>
                <button
                  type="button"
                  className="arena-btn-secondary"
                  onClick={() =>
                    setActiveSession((p) => (p ? { ...p, reviewFilter: 'all', chapterFilter: 'ALL' } : p))
                  }
                >
                  重設篩選顯示全部
                </button>
              </div>
            ) : (
              <div className="arena-review-list">
                {visibleReviewQuestions.map((q) => {
                  const resp = responses[q.id] || {};
                  const g = getEffectiveQuestionGrade(q);
                  const isUnrecorded = g.status === 'unrecorded';
                  const isFlagged = flaggedSet.has(q.id);
                  const elimList = Array.isArray(eliminated?.[q.id]) ? eliminated[q.id] : [];
                  const qPassage = q.passageId
                    ? (exam?.passages || []).find((p) => p.id === q.passageId) || null
                    : null;
                  const confLabel =
                    CONFIDENCE_OPTIONS.find((c) => c.id === resp.confidence)?.label || '未標記信心';
                  const cardSourceRef = `${displaySubject}::${String(q.chapter || '').trim()}::${q.id || q.number || ''}`;
                  const alreadyInFlashcards = flashcardSourceRefSet.has(cardSourceRef);

                  return (
                    <div
                      key={q.id}
                      id={`arena-review-q-${q.id}`}
                      className={`arena-review-card status-${g.status} ${g.isBlindSpot ? 'is-blindspot' : ''}`}
                    >
                      <div className="arena-review-card-head">
                        <div className="arena-q-badges">
                          <span className="arena-q-num">Q{q.number}</span>
                          <span className={`arena-status-badge status-${g.status}`}>
                            {g.status === 'correct' && <><CheckCircle2 size={13} /> 正確 ({g.earnedPoints}/{g.maxPoints})</>}
                            {g.status === 'partial' && <><AlertTriangle size={13} /> 部分對 ({g.earnedPoints}/{g.maxPoints})</>}
                            {g.status === 'wrong' && <><XCircle size={13} /> 錯誤 (0/{g.maxPoints})</>}
                            {g.status === 'pending' && <><Clock size={13} /> 待自評 ({g.maxPoints} 分)</>}
                            {g.status === 'unrecorded' && <><CheckCircle2 size={13} /> 未列入盲區（舊版未詳記）</>}
                          </span>
                          {!isUnrecorded && (
                            <span className={`arena-chip conf-tag-${resp.confidence || 'none'}`}>
                              信心：{confLabel}
                            </span>
                          )}
                          {isFlagged && (
                            <span className="arena-chip warning"><Flag size={11} /> 已插旗</span>
                          )}
                          {q.chapter && <span className="arena-chip muted">{q.chapter}</span>}
                          {q.subtopic && <span className="arena-chip muted">{q.subtopic}</span>}
                          {q.isSpacedRecall && (
                            <span className="arena-chip recall"><RotateCcw size={11} /> 回馬槍</span>
                          )}
                        </div>

                        {onUpdateFlashcards && exam && (
                          <div style={{ flexShrink: 0 }}>
                            {alreadyInFlashcards ? (
                              <span className="arena-chip" style={{ color: 'var(--accent-purple)' }}>
                                <Zap size={12} /> 已收錄閃卡
                              </span>
                            ) : (
                              <button
                                type="button"
                                className="arena-btn-ghost"
                                style={{ padding: '4px 9px', fontSize: '0.75rem' }}
                                onClick={() => handlePromoteReviewQuestionToFlashcard(exam, q, g, resp)}
                                title="將此題加入主動回憶閃卡庫"
                              >
                                <Zap size={12} /> 加入閃卡
                              </button>
                            )}
                          </div>
                        )}
                      </div>

                      {qPassage && (
                        <details className="arena-review-passage">
                          <summary>
                            <BookOpen size={13} /> 展開閱讀文章：{qPassage.title}
                          </summary>
                          <div className="arena-review-passage-body">
                            <MarkdownBlock content={qPassage.content} />
                          </div>
                        </details>
                      )}

                      <div className="arena-review-prompt">
                        <MarkdownBlock content={q.prompt} />
                      </div>

                      {/* MCQ Full Option Breakdown vs Text Answer Comparison */}
                      {q.type === 'mcq' && Array.isArray(q.options) && q.options.length > 0 ? (
                        <div className="arena-review-mcq-list">
                          {q.options.map((opt) => {
                            const isCorrectOpt = String(q.answer || '').trim().toUpperCase() === opt.key;
                            const isUserPick = !isUnrecorded && String(resp.answer || '').trim().toUpperCase() === opt.key;
                            const wasEliminated = !isUnrecorded && elimList.includes(opt.key);
                            const stateClass = isCorrectOpt
                              ? 'is-correct'
                              : isUserPick
                                ? 'is-wrong-pick'
                                : '';
                            return (
                              <div key={opt.key} className={`arena-review-mcq-opt ${stateClass}`}>
                                <span className="arena-mcq-key">{opt.key}</span>
                                <div className="arena-mcq-text">
                                  <MarkdownBlock content={opt.text} />
                                </div>
                                <div className="arena-review-opt-tags">
                                  {wasEliminated && (
                                    <span className="arena-opt-tag is-elim"><EyeOff size={11} /> 曾排除</span>
                                  )}
                                  {isCorrectOpt && (
                                    <span className="arena-opt-tag is-correct"><Check size={12} /> 正確答案</span>
                                  )}
                                  {isUserPick && !isCorrectOpt && (
                                    <span className="arena-opt-tag is-wrong"><X size={12} /> 你的選擇</span>
                                  )}
                                  {isUserPick && isCorrectOpt && (
                                    <span className="arena-opt-tag is-picked">你的選擇</span>
                                  )}
                                </div>
                              </div>
                            );
                          })}
                          {isUnrecorded ? (
                            <div className="arena-review-unrecorded-note">
                              舊版紀錄未保存此題當時所選選項（本題未列入錯題或盲區）
                            </div>
                          ) : (
                            !resp.answer && (
                              <div className="arena-review-unanswered-note">本題未作答</div>
                            )
                          )}
                        </div>
                      ) : (
                        <div className="arena-answer-compare">
                          <div className="arena-compare-box">
                            <div className="arena-compare-label">你的作答</div>
                            <div className="arena-compare-value">
                              {isUnrecorded ? (
                                <span className="arena-dim">（舊版未保存此題作答內容，本題未列入盲區）</span>
                              ) : resp.answer ? (
                                <MarkdownBlock content={formatAnswerForMathPreview(resp.answer)} />
                              ) : (
                                <span className="arena-dim">（未作答）</span>
                              )}
                            </div>
                          </div>
                          <div className="arena-compare-box is-truth">
                            <div className="arena-compare-label">標準答案</div>
                            <div className="arena-compare-value">
                              <MarkdownBlock content={q.answer} />
                            </div>
                          </div>
                        </div>
                      )}

                      {resp.scratchpad && (
                        <div className="arena-review-scratchpad">
                          <div className="arena-compare-label">你的考場草稿筆記</div>
                          <pre>{resp.scratchpad}</pre>
                        </div>
                      )}

                      {/* Manual Self-Grading for Fill / Calculation */}
                      {q.type !== 'mcq' && !isUnrecorded && canShowSelfGradeControls && (
                        <div className="arena-self-grade-bar">
                          <span>對照下方標準步驟自評給分：</span>
                          <div className="arena-self-grade-btns">
                            <button
                              type="button"
                              className={`arena-sg-btn tone-emerald ${resp.selfGrade === 'correct' ? 'active' : ''}`}
                              onClick={() => updateQuestionResponse(q.id, { selfGrade: 'correct' })}
                            >
                              <CheckCircle2 size={14} /> 全對 ({q.points} 分)
                            </button>
                            <button
                              type="button"
                              className={`arena-sg-btn tone-amber ${resp.selfGrade === 'partial' ? 'active' : ''}`}
                              onClick={() => updateQuestionResponse(q.id, { selfGrade: 'partial' })}
                            >
                              <AlertTriangle size={14} /> 部分對 ({Math.round(q.points * 0.5 * 10) / 10} 分)
                            </button>
                            <button
                              type="button"
                              className={`arena-sg-btn tone-danger ${resp.selfGrade === 'wrong' ? 'active' : ''}`}
                              onClick={() => updateQuestionResponse(q.id, { selfGrade: 'wrong' })}
                            >
                              <XCircle size={14} /> 錯誤 (0 分)
                            </button>
                          </div>
                        </div>
                      )}

                      {/* Solution & Pitfalls */}
                      {(q.solution || q.coreFormula || q.pitfall || q.mnemonic) && (
                        <div className="arena-solution-panel">
                          {q.solution && (
                            <>
                              <div className="arena-solution-title">完整詳解</div>
                              <MarkdownBlock content={q.solution} />
                            </>
                          )}

                          <div className="arena-insight-grid">
                            {q.coreFormula && (
                              <div className="arena-insight-box tone-blue">
                                <div className="arena-insight-label"><Pin size={13} /> 核心公式 / 定義</div>
                                <MarkdownBlock content={q.coreFormula} />
                              </div>
                            )}
                            {q.pitfall && (
                              <div className="arena-insight-box tone-amber">
                                <div className="arena-insight-label"><AlertTriangle size={13} /> 易錯陷阱</div>
                                <MarkdownBlock content={q.pitfall} />
                              </div>
                            )}
                            {q.mnemonic && (
                              <div className="arena-insight-box tone-purple">
                                <div className="arena-insight-label"><Lightbulb size={13} /> 一句話考前口訣</div>
                                <MarkdownBlock content={q.mnemonic} />
                              </div>
                            )}
                          </div>
                        </div>
                      )}
                    </div>
                  );
                })}
              </div>
            )}
          </>
        )}

        {confirmModal === 'retake' && exam && (
          <div className="arena-modal-backdrop" onClick={() => setConfirmModal(null)}>
            <div
              ref={confirmModalRef}
              role="dialog"
              aria-modal="true"
              aria-label="重寫本卷確認"
              tabIndex={-1}
              className="arena-confirm-modal"
              onClick={(e) => e.stopPropagation()}
            >
              <div className="arena-confirm-head">
                <h3>重新作答本卷？</h3>
                <button type="button" className="arena-icon-btn" onClick={() => setConfirmModal(null)} aria-label="關閉視窗">
                  <X size={16} />
                </button>
              </div>
              <p className="arena-confirm-desc">
                目前的作答紀錄已保留在「作答紀錄」中（若未評完亦可日後續評）。確定要另開一次全新計時作答嗎？
              </p>
              <div className="arena-confirm-actions">
                <button type="button" className="arena-btn-ghost" onClick={() => setConfirmModal(null)}>
                  取消
                </button>
                <button
                  type="button"
                  className="arena-btn-primary"
                  onClick={() => startExamSession(exam, activeSession.relativePath)}
                >
                  <RotateCcw size={14} /> 另開重寫
                </button>
              </div>
            </div>
          </div>
        )}
      </div>
    );
  }

  // =========================================================================
  // RENDER: ARENA HUB (Library / Mistakes / Decay / History)
  // =========================================================================
  const gapToRegular = Math.round((projection.cutoff115Regular - projection.weightedTotal) * 10) / 10;
  const gapToSafe = Math.round((projection.target116Safe - projection.weightedTotal) * 10) / 10;

  const hideHubChrome = subTab === 'flashcards' && isFlashcardStudying;

  return (
    <div className="arena-hub">
      {/* Top NTHU CS A4 Projection Hero */}
      {!hideHubChrome && (
      <section className="arena-hero-card">
        <div className="arena-hero-left">
          <div className="arena-hero-eyebrow">
            <Crosshair size={14} />
            <span>116 台聯大 A4 · 清大資工 (405) 刷題戰情室</span>
          </div>
          <div className="arena-hero-score-row">
            <div className="arena-hero-total">
              {projection.weightedTotal}
              <span> / 500</span>
            </div>
            <div className="arena-hero-gap">
              {gapToRegular > 0 ? (
                <span className="arena-gap-pill is-warn">距 115 正取 (442) 差 {gapToRegular} 分</span>
              ) : (
                <span className="arena-gap-pill is-ok">已超越 115 正取線 (442)</span>
              )}
              {gapToSafe > 0 ? (
                <span className="arena-gap-pill is-target">距 116 安全目標 (454) 差 {gapToSafe} 分</span>
              ) : (
                <span className="arena-gap-pill is-ok">達標 454 安全區</span>
              )}
            </div>
          </div>

          <div className="arena-subject-meters">
            {Object.values(SUBJECT_CONFIG).map((cfg) => {
              const score = projection.scores[cfg.key];
              const isLive = projection.hasLiveAttempt[cfg.key];
              return (
                <div key={cfg.key} className="arena-meter-item">
                  <div className="arena-meter-head">
                    <span className="arena-meter-name">
                      {cfg.label} <small>×{cfg.weight}</small>
                    </span>
                    <span className="arena-meter-val">
                      <strong>{score}</strong> / 目標 {cfg.target116}
                      <em className="arena-meter-src">{isLive ? '最新實測' : '115基準'}</em>
                    </span>
                  </div>
                  <div className="arena-meter-track">
                    <div
                      className="arena-meter-fill"
                      style={{ width: `${Math.min(100, score)}%`, background: cfg.color }}
                    />
                  </div>
                </div>
              );
            })}
          </div>
        </div>

        <div className="arena-hero-right">
          <div className="arena-kpi-grid">
            <button type="button" className="arena-kpi-box" onClick={() => setSubTab('library')}>
              <BookOpen size={17} />
              <strong>{exams.length}</strong>
              <span>已收錄互動卷</span>
            </button>
            <button type="button" className="arena-kpi-box is-danger" onClick={() => setSubTab('mistakes')}>
              <Flame size={17} />
              <strong>{unresolvedMistakes.length}</strong>
              <span>待攻克錯題盲區</span>
            </button>
            <button type="button" className="arena-kpi-box is-amber" onClick={() => setSubTab('decay')}>
              <Brain size={17} />
              <strong>{overdueDecayRows.length}</strong>
              <span>記憶衰減待喚醒</span>
            </button>
            <button
              type="button"
              className="arena-kpi-box is-purple"
              onClick={() => setSubTab('flashcards')}
            >
              <Zap size={17} />
              <strong>{flashcardStats.dueCount > 0 ? `${flashcardStats.dueCount} 到期` : `${flashcardStats.totalActive} 張`}</strong>
              <span>主動回憶閃卡{flashcardStats.streakDays > 0 ? ` · ${flashcardStats.streakDays}天` : ''}</span>
            </button>
          </div>
        </div>
      </section>
      )}

      {!hideHubChrome && draftsList.length > 0 && (
        <div className="arena-review-resume-banner is-draft" role="status">
          <div style={{ display: 'flex', flexDirection: 'column', gap: '6px', flex: 1, minWidth: 0 }}>
            <div style={{ display: 'flex', alignItems: 'center', gap: '8px', fontWeight: 700, fontSize: '0.86rem' }}>
              <Clock size={15} style={{ color: 'var(--accent-blue)', flexShrink: 0 }} />
              <span>有 {draftsList.length} 份尚未寫完的考卷草稿（跨平台已同步）</span>
            </div>
            <div style={{ display: 'flex', flexDirection: 'column', gap: '6px' }}>
              {draftsList.map((d) => {
                const matched = exams.find(
                  (e) => (d.relativePath && e.relativePath === d.relativePath) || (d.examId && e.data?.id === d.examId)
                );
                const title = d.examTitle || matched?.data?.title || d.examId;
                const answered = Object.values(d.responses || {}).filter((r) => String(r?.answer || '').trim() !== '').length;
                const totalQ = d.examSnapshot?.questions?.length || matched?.data?.questions?.length || '?';
                return (
                  <div key={d.examId} className="arena-resume-row">
                    <span className="arena-resume-title">
                      {d.subject ? `[${d.subject}] ` : ''}{title}
                      <small className="arena-resume-meta"> · 已答 {answered}/{totalQ} 題</small>
                    </span>
                    <div style={{ display: 'flex', gap: '6px', flexShrink: 0 }}>
                      <button
                        type="button"
                        className="arena-btn-primary"
                        style={{ padding: '5px 11px', fontSize: '0.78rem' }}
                        onClick={() => resumeTakingDraftEntry(d)}
                      >
                        <Play size={12} /> 繼續作答
                      </button>
                      <button
                        type="button"
                        className="arena-btn-ghost"
                        style={{ padding: '5px 9px', fontSize: '0.78rem' }}
                        onClick={() => setPendingDiscardDraftId(d.examId)}
                      >
                        刪除
                      </button>
                    </div>
                  </div>
                );
              })}
            </div>
          </div>
        </div>
      )}

      {!hideHubChrome && reviewDraftsList.length > 0 && (
        <div className="arena-review-resume-banner" role="status">
          <div style={{ display: 'flex', flexDirection: 'column', gap: '6px', flex: 1, minWidth: 0 }}>
            <div style={{ display: 'flex', alignItems: 'center', gap: '8px', fontWeight: 700, fontSize: '0.86rem' }}>
              <AlertTriangle size={16} style={{ color: 'var(--accent-primary)', flexShrink: 0 }} />
              <span>有 {reviewDraftsList.length} 份待自評／尚未同步狀態表的考卷紀錄（跨平台已同步）</span>
            </div>
            <div style={{ display: 'flex', flexDirection: 'column', gap: '6px' }}>
              {reviewDraftsList.map((rd) => (
                <div key={rd.attemptId} className="arena-resume-row">
                  <span className="arena-resume-title">
                    {rd.subject ? `[${rd.subject}] ` : ''}{rd.examTitle}
                    <small className="arena-resume-meta">
                      {rd.pendingCount > 0 ? ` · 待自評 ${rd.pendingCount} 題` : ' · 待同步狀態表'}
                    </small>
                  </span>
                  <div style={{ display: 'flex', gap: '6px', flexShrink: 0 }}>
                    <button
                      type="button"
                      className="arena-btn-primary"
                      style={{ padding: '5px 11px', fontSize: '0.78rem' }}
                      onClick={() => resumeReviewDraft(rd)}
                    >
                      繼續自評與同步
                    </button>
                    <button
                      type="button"
                      className="arena-btn-ghost"
                      style={{ padding: '5px 9px', fontSize: '0.78rem' }}
                      onClick={() => setPendingDiscardReviewId(rd.attemptId)}
                    >
                      清除
                    </button>
                  </div>
                </div>
              ))}
            </div>
          </div>
        </div>
      )}

      {!hideHubChrome && examLoadError && (
        <div className="arena-pending-banner">
          <AlertTriangle size={16} style={{ flexShrink: 0 }} />
          <span>{examLoadError}</span>
        </div>
      )}

      {/* Sub-navigation & Subject Filter */}
      {!hideHubChrome && (
      <div className="arena-toolbar">
        <div className="arena-subtabs">
          <button
            type="button"
            className={`arena-subtab ${subTab === 'library' ? 'active' : ''}`}
            onClick={() => setSubTab('library')}
          >
            <BookOpen size={15} /> 試卷庫 ({exams.length})
          </button>
          <button
            type="button"
            className={`arena-subtab ${subTab === 'mindmap' ? 'active' : ''}`}
            onClick={() => setSubTab('mindmap')}
          >
            <GitBranch size={15} /> 題庫知識樹 (
            {Object.values(questionBanks).reduce(
              (acc, b) => acc + (b?.problems?.length || 0),
              0
            )}
            )
          </button>
          <button
            type="button"
            className={`arena-subtab ${subTab === 'flashcards' ? 'active' : ''}`}
            onClick={() => setSubTab('flashcards')}
          >
            <Zap size={15} /> 錯題快答 ({flashcardStats.dueCount > 0 ? `${flashcardStats.dueCount} 到期` : flashcardStats.totalActive})
          </button>
          <button
            type="button"
            className={`arena-subtab ${subTab === 'mistakes' ? 'active' : ''}`}
            onClick={() => setSubTab('mistakes')}
          >
            <Flame size={15} /> 錯題重練 ({unresolvedMistakes.length})
          </button>
          <button
            type="button"
            className={`arena-subtab ${subTab === 'decay' ? 'active' : ''}`}
            onClick={() => setSubTab('decay')}
          >
            <Brain size={15} /> 記憶衰減 ({overdueDecayRows.length})
          </button>
          <button
            type="button"
            className={`arena-subtab ${subTab === 'history' ? 'active' : ''}`}
            onClick={() => setSubTab('history')}
          >
            <History size={15} /> 作答紀錄 ({history.length})
          </button>
        </div>

        <div className="arena-toolbar-right">
          {subjectFilterOptions.length > 5 ? (
            <select
              className="arena-subject-select"
              aria-label="篩選科目"
              value={subjectFilter}
              onChange={(e) => setSubjectFilter(e.target.value)}
            >
              {subjectFilterOptions.map((subj) => (
                <option key={subj} value={subj}>
                  {subj === 'ALL' ? '全部科目' : subj}
                </option>
              ))}
            </select>
          ) : (
            <div className="arena-subject-pills">
              {subjectFilterOptions.map((subj) => (
                <button
                  key={subj}
                  type="button"
                  className={`arena-pill-btn ${subjectFilter === subj ? 'active' : ''}`}
                  onClick={() => setSubjectFilter(subj)}
                >
                  {subj === 'ALL' ? '全部科目' : subj}
                </button>
              ))}
            </div>
          )}

          <button
            type="button"
            className="arena-btn-primary"
            onClick={() => setIsGenModalOpen(true)}
            title="自動讀取本機歷屆考古題與弱點狀態，一鍵生成可互動計時作答的 .exam.json 試卷"
          >
            <Wand2 size={14} /> AI 生成試卷
          </button>

          <button
            type="button"
            className="arena-btn-secondary"
            onClick={loadWorkspaceArenaData}
            disabled={isLoadingExams}
            title="重新掃描 Test_Bank/ 內的所有 .exam.json"
          >
            <RefreshCw size={14} className={isLoadingExams ? 'spin' : ''} />
            重新掃描
          </button>

          <button
            type="button"
            className="arena-btn-secondary"
            onClick={() => fileInputRef.current?.click()}
            title="手動匯入 .exam.json 試卷"
          >
            <Upload size={14} /> 匯入 JSON
          </button>
          <input
            ref={fileInputRef}
            type="file"
            accept=".json"
            style={{ display: 'none' }}
            onChange={handleImportExamJson}
          />
        </div>
      </div>
      )}

      {/* ================= SUBTAB: QUESTION BANK MINDMAP ================= */}
      {subTab === 'mindmap' && (
        <Suspense fallback={<ViewSkeleton />}>
          <QuestionBankMindmap
            questionBanks={questionBanks}
            isLoadingBanks={isLoadingBanks}
            decayRows={decayRows}
            mistakeBank={mistakeBank}
            history={history}
            initialSubject={subjectFilter !== 'ALL' ? subjectFilter : '微積分'}
            onStartCustomDrill={(customExam) => startExamSession(customExam, '')}
            onReloadBanks={loadQuestionBanks}
            showToast={showToast}
          />
        </Suspense>
      )}

      {/* ================= SUBTAB 1: LIBRARY ================= */}
      {subTab === 'library' && (
        <div className="arena-exam-grid">
          {filteredExams.length === 0 ? (
            <div className="arena-empty-card">
              <Sparkles size={28} />
              <h3>尚無符合篩選的互動試卷 (.exam.json)</h3>
              <p>
                {isElectron
                  ? '可直接點擊下方「AI 生成試卷」讀取本機歷屆考古題產出新考卷，或點擊「重新掃描」載入工作區既有檔案。'
                  : '網頁版會自動從 Supabase 雲端載入試卷；你也可以直接點下方「AI 生成試卷」線上命題，或點擊「重新掃描」／「匯入 JSON」。'}
              </p>
              <div style={{ display: 'flex', gap: '8px', marginTop: '8px', flexWrap: 'wrap', justifyContent: 'center' }}>
                <button type="button" className="arena-btn-primary" onClick={() => setIsGenModalOpen(true)}>
                  <Wand2 size={15} /> 立即 AI 生成互動試卷
                </button>
                <button type="button" className="arena-btn-secondary" onClick={loadWorkspaceArenaData}>
                  <RefreshCw size={14} /> 重新掃描
                </button>
              </div>
            </div>
          ) : (
            filteredExams.map((entry) => {
              const ex = entry.data || {};
              const qList = ex.questions || [];
              const recallCount = qList.filter((q) => q.isSpacedRecall).length;
              const lastAttempt = latestAttemptByExamId[ex.id];
              const subjMeta = SUBJECT_CONFIG[ex.subject];
              const draft = ex.id ? draftsMap[ex.id] : null;
              const draftAnswered = draft
                ? Object.values(draft.responses || {}).filter((r) => String(r?.answer || '').trim() !== '').length
                : 0;

              return (
                <article key={entry.relativePath || ex.id} className="arena-exam-card">
                  <div className="arena-exam-card-top">
                    <span
                      className="arena-subj-tag"
                      style={{
                        background: subjMeta ? `${subjMeta.color}18` : undefined,
                        color: subjMeta?.color,
                      }}
                    >
                      {ex.subject || '一般科目'}
                      {subjMeta ? ` ×${subjMeta.weight}` : ''}
                    </span>
                    <div style={{ display: 'flex', alignItems: 'center', gap: '6px' }}>
                      {draft && (
                        <span className="arena-draft-badge">
                          進行中 · {draftAnswered}/{qList.length}
                        </span>
                      )}
                      <span className="arena-mode-tag">
                        {MODE_LABELS[ex.mode] || ex.mode || '模擬卷'}
                      </span>
                    </div>
                  </div>

                  <h3 className="arena-exam-card-title">{ex.title}</h3>
                  <p className="arena-exam-card-desc">{ex.instructions}</p>

                  <div className="arena-exam-card-stats">
                    <span><FileText size={13} /> {qList.length} 題 · {ex.totalPoints || 100} 分</span>
                    <span><Clock size={13} /> {ex.timeLimitMinutes || 60} 分鐘</span>
                    {recallCount > 0 && (
                      <span className="is-recall"><RotateCcw size={13} /> {recallCount} 題回馬槍</span>
                    )}
                    {ex.targetScore && (
                      <span><Award size={13} /> 目標 {ex.targetScore}+</span>
                    )}
                  </div>

                  {lastAttempt && (
                    <button
                      type="button"
                      className="arena-last-attempt is-clickable"
                      onClick={() => openHistoryAttemptDetail(lastAttempt, { returnTab: 'library' })}
                      title="點擊檢視上次作答的逐題詳情與錯題詳解"
                    >
                      <Target size={13} />
                      <span>
                        上次實測 ({lastAttempt.date})：<strong>{lastAttempt.percentage}%</strong>
                        （盲區 {lastAttempt.blindSpotCount} 題）
                      </span>
                      <span className="arena-last-attempt-cta">
                        查看詳情 <ArrowRight size={12} />
                      </span>
                    </button>
                  )}

                  <div className="arena-exam-card-actions">
                    {draft ? (
                      <>
                        <button
                          type="button"
                          className="arena-btn-primary"
                          onClick={() => startExamSession(ex, entry.relativePath, { resumeDraft: true })}
                        >
                          <Play size={14} /> 繼續上次作答
                        </button>
                        <button
                          type="button"
                          className="arena-btn-secondary"
                          onClick={() => startExamSession(ex, entry.relativePath, { resumeDraft: false })}
                          title="清除暫存進度並重新計時"
                        >
                          <RotateCcw size={13} /> 重頭開始
                        </button>
                      </>
                    ) : (
                      <button
                        type="button"
                        className="arena-btn-primary"
                        onClick={() => startExamSession(ex, entry.relativePath)}
                      >
                        <Play size={14} /> 開始計時作答
                      </button>
                    )}

                    {ex.sourceMarkdown && (
                      <button
                        type="button"
                        className="arena-btn-ghost"
                        onClick={() =>
                          onPreviewFile?.({
                            title: `${ex.title}（原卷 Markdown）`,
                            path: ex.sourceMarkdown,
                            format: 'md',
                          })
                        }
                      >
                        原卷 MD
                      </button>
                    )}
                  </div>
                </article>
              );
            })
          )}
        </div>
      )}

      {/* ================= SUBTAB 1.5: ACTIVE RECALL FLASHCARDS ================= */}
      {subTab === 'flashcards' && (
        <Suspense fallback={<ViewSkeleton />}>
          <FlashcardHub
            store={flashcardsStore}
            subjectFilter={subjectFilter}
            courses={courses}
            decayRows={decayRows}
            mistakeBank={mistakeBank}
            onUpdateStore={onUpdateFlashcards}
            onResyncFromMd={onResyncFlashcardsFromMd}
            onPreviewFile={onPreviewFile}
            onOpenAiSettings={onOpenAiSettings}
            showToast={showToast}
            pendingAction={pendingFlashcardAction}
            onConsumePendingAction={() => setPendingFlashcardAction(null)}
            onStudyActiveChange={setIsFlashcardStudying}
          />
        </Suspense>
      )}

      {/* ================= SUBTAB 2: MISTAKE BANK ================= */}
      {subTab === 'mistakes' && (
        <div className="arena-mistakes-panel">
          <div className="arena-panel-header">
            <div>
              <h3>錯題與盲區重練清單（含答錯、靠猜、忘記公式）</h3>
              <p>每次交卷並同步後自動彙整；重練時「答對且標記會寫」即自動解除，也可一鍵轉為 SM-2 主動回憶閃卡。</p>
            </div>
            <div style={{ display: 'flex', gap: '8px', flexWrap: 'wrap' }}>
              <button
                type="button"
                className="arena-btn-secondary"
                disabled={filteredMistakes.length === 0}
                onClick={() => handlePromoteAllMistakesToFlashcards(filteredMistakes)}
                title="將目前篩選的所有錯題批量轉為結構化閃卡（自動去重）"
              >
                <Zap size={14} /> 全部轉為閃卡
              </button>
              <button
                type="button"
                className="arena-btn-primary"
                disabled={filteredMistakes.length === 0}
                onClick={() => startMistakeRetrySession(subjectFilter)}
              >
                <Flame size={15} />
                啟動無提示回馬槍重練 ({filteredMistakes.length} 題)
              </button>
            </div>
          </div>

          {filteredMistakes.length === 0 ? (
            <div className="arena-empty-card">
              <CheckCircle2 size={28} />
              <h3>目前沒有待修補的錯題盲區</h3>
              <p>完成任一份診斷卷或模擬卷並點擊「儲存並同步」後，所有答錯、靠猜與忘記公式的題目會自動進入此清單。</p>
            </div>
          ) : (
            <div className="arena-mistake-list">
              {filteredMistakes.map((m) => {
                const alreadyInFlashcards = flashcardSourceRefSet.has(m.key);
                return (
                <div key={m.key} className="arena-mistake-item">
                  <div className="arena-mistake-head">
                    <div className="arena-q-badges">
                      <span className="arena-chip">{m.subject}</span>
                      <span className="arena-chip muted">{m.chapter}</span>
                      {m.reasons.map((r) => (
                        <span key={r} className="arena-chip danger">{r}</span>
                      ))}
                      <span className="arena-chip">累計失誤 {m.missCount} 次</span>
                    </div>
                    <div style={{ display: 'flex', alignItems: 'center', gap: '6px' }}>
                      {alreadyInFlashcards ? (
                        <span className="arena-chip" style={{ color: 'var(--accent-purple)' }}>
                          <Zap size={12} /> 已收錄閃卡
                        </span>
                      ) : (
                        <button
                          type="button"
                          className="arena-btn-ghost"
                          onClick={() => handlePromoteMistakeToFlashcard(m)}
                          title="將此錯題轉為結構化主動回憶閃卡"
                        >
                          <Zap size={13} /> 轉為閃卡
                        </button>
                      )}
                      <button
                        type="button"
                        className="arena-btn-ghost"
                        onClick={() => toggleMistakeResolved(m.key)}
                      >
                        <Check size={14} /> 標記已攻克
                      </button>
                    </div>
                  </div>
                  <div className="arena-mistake-body">
                    <MarkdownBlock content={m.question?.prompt || ''} />
                  </div>
                  {m.question?.mnemonic && (
                    <div className="arena-mistake-mnemonic">
                      <Lightbulb size={14} /> 速記口訣：{m.question.mnemonic}
                    </div>
                  )}
                </div>
                );
              })}
            </div>
          )}
        </div>
      )}

      {/* ================= SUBTAB 3: MEMORY DECAY DASHBOARD ================= */}
      {subTab === 'decay' && (
        <div className="arena-decay-panel">
          <div className="arena-panel-header">
            <div>
              <h3>記憶衰減與間隔複習排程看板</h3>
              <p>即時解析 Consolidated_Learning_Status.md；超過半衰期或標記 🔴 的章節會優先被混入新考卷回馬槍。</p>
            </div>
            <div className="arena-panel-header-actions">
              <button
                type="button"
                className="arena-btn-secondary"
                onClick={() =>
                  onPreviewFile?.({
                    title: '116 綜合學習狀態追蹤表',
                    path: ARENA_PATHS.CONSOLIDATED_STATUS,
                    format: 'md',
                  })
                }
              >
                <FileText size={14} /> 開啟狀態表 MD
              </button>
              <button
                type="button"
                className="arena-btn-secondary"
                onClick={() => setSubTab('flashcards')}
              >
                <Zap size={14} /> 開啟主動回憶閃卡 ({flashcardStats.dueCount} 到期)
              </button>
            </div>
          </div>

          {decayLoadError ? (
            <div className="arena-empty-card">
              <Filter size={26} />
              <h3>{decayLoadError}</h3>
              <p>請點擊上方「重新掃描」或等待雲端同步完成，即可自動載入章節記憶衰減狀態。</p>
            </div>
          ) : (
            <div className="arena-decay-grid">
              {filteredDecayRows.map((row) => {
                const pct = Math.min(100, Math.round(row.decayRatio * 100));
                const tone = row.status.includes('🔴') || row.decayRatio >= 1
                  ? 'danger'
                  : row.decayRatio >= 0.65 || row.status.includes('🟡')
                    ? 'amber'
                    : 'emerald';

                return (
                  <div key={row.id} className={`arena-decay-card tone-${tone}`}>
                    <div className="arena-decay-top">
                      <span className="arena-chip">{row.subject}</span>
                      <span className="arena-decay-status">
                        {row.status} {row.stability}
                      </span>
                    </div>
                    <h4 className="arena-decay-chapter">{row.chapter}</h4>
                    <div className="arena-decay-bar-wrap">
                      <div className="arena-decay-bar-label">
                        <span>距上次複習 <strong>{row.daysSince}</strong> 天 / 半衰期 {row.halfLifeDays} 天</span>
                        <span>{row.isOverdue ? '需立即喚醒' : `下次 ${row.nextReviewDate}`}</span>
                      </div>
                      <div className="arena-meter-track">
                        <div className={`arena-decay-fill tone-${tone}`} style={{ width: `${pct}%` }} />
                      </div>
                    </div>
                    <p className="arena-decay-notes">{row.notes}</p>
                  </div>
                );
              })}
            </div>
          )}
        </div>
      )}

      {/* ================= SUBTAB 4: HISTORY ================= */}
      {subTab === 'history' && (() => {
        const filteredHistory = subjectFilter === 'ALL'
          ? history
          : history.filter((h) => h.subject === subjectFilter);
        return (
        <div className="arena-history-panel">
          {filteredHistory.length === 0 ? (
            <div className="arena-empty-card">
              <History size={28} />
              <h3>{history.length === 0 ? '尚無刷題紀錄' : `目前無「${subjectFilter}」的刷題紀錄`}</h3>
              <p>前往「試卷庫」完成第一份 116 喚醒診斷卷，系統將自動追蹤你的清大資工加權預估總分變化。</p>
            </div>
          ) : (
            <div className="arena-history-table-wrap">
              <table className="arena-history-table">
                <thead>
                  <tr>
                    <th>日期</th>
                    <th>科目</th>
                    <th>試卷名稱</th>
                    <th>狀態</th>
                    <th>得分</th>
                    <th>耗時</th>
                    <th>會寫對 / 靠猜對 / 遺忘</th>
                    <th>盲區題數</th>
                    <th>操作</th>
                  </tr>
                </thead>
                <tbody>
                  {filteredHistory.map((h) => {
                    const pendingCnt = Number(h.pendingCount || 0);
                    const rd = reviewDraftsMap[h.id] || null;
                    const isPartial = h.status === 'partial_review' || pendingCnt > 0;
                    const timeStr = formatAttemptTime(h.timestamp);
                    const hasFullResponses =
                      (h.responses && Object.keys(h.responses).length > 0) ||
                      (Array.isArray(h.questionSummaries) && h.questionSummaries.length > 0) ||
                      Boolean(rd);
                    return (
                      <tr
                        key={h.id}
                        className="arena-history-row"
                        onClick={() => openHistoryAttemptDetail(h, { returnTab: 'history' })}
                        title="點擊檢視本次作答的逐題詳情與詳解"
                      >
                        <td>
                          <div className="arena-history-date">{h.date}</div>
                          {timeStr && <div className="arena-history-sub">{timeStr}</div>}
                        </td>
                        <td><span className="arena-chip">{h.subject}</span></td>
                        <td>
                          <div className="arena-history-title">{h.examTitle}</div>
                          <div className="arena-history-sub">
                            {MODE_LABELS[h.mode] || h.mode || '模擬卷'}
                            {!hasFullResponses && ' · 舊版紀錄（可從錯題還原）'}
                          </div>
                        </td>
                        <td>
                          {isPartial ? (
                            <span className="arena-chip warning">待自評 {pendingCnt} 題</span>
                          ) : (
                            <span className="arena-chip success">已完成</span>
                          )}
                        </td>
                        <td>
                          <strong>{h.earnedPoints}/{h.maxPoints}</strong> ({h.percentage}%)
                        </td>
                        <td>{formatSeconds(h.elapsedSeconds)}</td>
                        <td>
                          {h.confidentCorrect} / {h.guessedCorrect} / {h.forgotCount}
                        </td>
                        <td>
                          <span className={`arena-chip ${h.blindSpotCount > 0 ? 'danger' : ''}`}>
                            {h.blindSpotCount} 題
                          </span>
                        </td>
                        <td>
                          {rd && isPartial ? (
                            <button
                              type="button"
                              className="arena-btn-primary"
                              style={{ padding: '5px 10px', fontSize: '0.75rem' }}
                              onClick={(e) => {
                                e.stopPropagation();
                                resumeReviewDraft(rd, { returnTab: 'history' });
                              }}
                            >
                              繼續自評
                            </button>
                          ) : (
                            <button
                              type="button"
                              className="arena-btn-secondary"
                              style={{ padding: '5px 10px', fontSize: '0.75rem' }}
                              onClick={(e) => {
                                e.stopPropagation();
                                openHistoryAttemptDetail(h, { returnTab: 'history' });
                              }}
                            >
                              <Eye size={13} /> 查看詳情
                            </button>
                          )}
                        </td>
                      </tr>
                    );
                  })}
                </tbody>
              </table>
            </div>
          )}
        </div>
        );
      })()}

      {pendingDiscardDraftId && (
        <div className="arena-modal-backdrop" onClick={() => setPendingDiscardDraftId(null)}>
          <div className="arena-confirm-modal" role="dialog" aria-modal="true" aria-label="刪除未完成考卷草稿" onClick={(e) => e.stopPropagation()}>
            <div className="arena-confirm-head">
              <h3>刪除此未完成考卷草稿？</h3>
              <button type="button" className="arena-icon-btn" onClick={() => setPendingDiscardDraftId(null)} aria-label="關閉視窗">
                <X size={16} />
              </button>
            </div>
            <p className="arena-confirm-desc">刪除後會同步從其他裝置移除此份未寫完的草稿。</p>
            <div className="arena-confirm-actions">
              <button type="button" className="arena-btn-ghost" onClick={() => setPendingDiscardDraftId(null)}>取消</button>
              <button
                type="button"
                className="arena-btn-danger-ghost"
                onClick={() => {
                  clearDraftForExam(pendingDiscardDraftId, { immediateCloud: true });
                  setPendingDiscardDraftId(null);
                  notify('已刪除此未完成考卷草稿');
                }}
              >
                確認刪除
              </button>
            </div>
          </div>
        </div>
      )}

      {pendingDiscardReviewId && (
        <div className="arena-modal-backdrop" onClick={() => setPendingDiscardReviewId(null)}>
          <div className="arena-confirm-modal" role="dialog" aria-modal="true" aria-label="清除待自評草稿" onClick={(e) => e.stopPropagation()}>
            <div className="arena-confirm-head">
              <h3>清除此待自評草稿？</h3>
              <button type="button" className="arena-icon-btn" onClick={() => setPendingDiscardReviewId(null)} aria-label="關閉視窗">
                <X size={16} />
              </button>
            </div>
            <p className="arena-confirm-desc">已寫入「作答紀錄」的得分摘要不會被刪除，但清除後將無法再回到逐題自評畫面。</p>
            <div className="arena-confirm-actions">
              <button type="button" className="arena-btn-ghost" onClick={() => setPendingDiscardReviewId(null)}>取消</button>
              <button
                type="button"
                className="arena-btn-danger-ghost"
                onClick={() => {
                  discardReviewDraft(pendingDiscardReviewId, { immediateCloud: true });
                  setPendingDiscardReviewId(null);
                  notify('已清除待自評草稿');
                }}
              >
                確認清除
              </button>
            </div>
          </div>
        </div>
      )}

      {/* AI Exam Generator Modal (lazy-mounted only when opened) */}
      {isGenModalOpen && (
        <Suspense fallback={null}>
          <ExamGeneratorModal
            isOpen={isGenModalOpen}
            onClose={() => setIsGenModalOpen(false)}
            initialSubject={subjectFilter === 'ALL' ? '微積分' : subjectFilter}
            availableCourses={courses}
            decayRows={decayRows}
            mistakeBank={mistakeBank}
            leechFlashcards={leechFlashcards}
            onExamSaved={handleExamGeneratedAndSaved}
            onStartExam={(examData, relPath) => startExamSession(examData, relPath)}
            onOpenSettings={onOpenAiSettings}
            onRequireUnlock={onRequireUnlock}
            showToast={showToast}
          />
        </Suspense>
      )}
    </div>
  );
});

export default ExamArena;
