import { memo, useState, useEffect, useMemo, useRef, useCallback } from 'react';
import {
  X,
  Maximize2,
  Minimize2,
  ExternalLink,
  FolderOpen,
  FileText,
  Code,
  BookOpen,
  Image as ImageIcon,
  CloudOff,
  Edit3,
  Save,
  Eye,
  Columns2,
  Check,
  AlertCircle,
  ArrowLeft,
  Bookmark,
  ArrowUpToLine,
} from 'lucide-react';
import 'katex/dist/katex.min.css';
import SlidingContainer from './SlidingContainer';
import ConfirmDialog from './ConfirmDialog';
import ViewSkeleton from './ViewSkeleton';
import { useModalA11y } from '../hooks/useModalA11y';
import { renderMarkdownWithKatex } from '../utils/markdownRenderer';
import MarkdownMermaidView from './MarkdownMermaidView';
import { openExternalUrl } from '../utils/academicUtils';
import {
  resolveMarkdownLink,
  isExternallyOpenedBinary,
  buildViewerFileFromPath,
  normalizeWorkspacePath,
} from '../utils/markdownLinkUtils';
import {
  fetchCloudAssetText,
  getCloudAssetUrl,
  isReferencePath,
  uploadTextAssetToCloud,
} from '../services/cloudAssetService';
import { pushCloudDoc, SYNC_KEYS } from '../services/cloudSyncService';
import { getResolvedCloudConfig } from '../services/supabaseClient';
import {
  getReadingPosition,
  saveReadingPosition,
} from '../services/readingPositionService';
import {
  canonicalizeHtmlEntries,
  flushHtmlStatesToCloud,
  getHtmlStateRecord,
  normalizeHtmlStateKey,
  saveHtmlState,
  subscribeHtmlStateUpdates,
} from '../services/htmlStateService';
import {
  createHtmlBridgeToken,
  injectHtmlStateBridge,
} from '../utils/htmlStateBridge';

function getRelativeOffsetTop(el, container) {
  const elRect = el.getBoundingClientRect();
  const containerRect = container.getBoundingClientRect();
  return elRect.top - containerRect.top + container.scrollTop;
}

function captureContainerScrollSnapshot(container, mdRoot) {
  if (!container) return null;
  const scrollTop = Math.max(0, container.scrollTop || 0);
  const scrollHeight = Math.max(0, container.scrollHeight || 0);
  const clientHeight = Math.max(0, container.clientHeight || 0);
  const viewportWidth = Math.max(0, container.clientWidth || 0);
  const maxScroll = Math.max(0, scrollHeight - clientHeight);
  const scrollRatio = maxScroll > 0 ? scrollTop / maxScroll : 0;

  const snapshot = {
    scrollTop,
    scrollRatio,
    scrollHeight,
    viewportWidth,
  };

  if (mdRoot) {
    const threshold = scrollTop + 28;
    const anchorCandidates = mdRoot.querySelectorAll('h1[id], h2[id], h3[id], h4[id], a[id], [id^="sec-"], [id^="q-"], [id^="ans-"]');
    let bestAnchor = null;
    let bestAnchorTop = -Infinity;
    for (const el of anchorCandidates) {
      if (!el.id) continue;
      const top = getRelativeOffsetTop(el, container);
      if (top <= threshold && top >= bestAnchorTop) {
        bestAnchor = el;
        bestAnchorTop = top;
      }
    }
    if (bestAnchor) {
      snapshot.anchorId = bestAnchor.id;
      snapshot.anchorOffset = Math.round(scrollTop - bestAnchorTop);
    }

    const headings = mdRoot.querySelectorAll('h1, h2, h3, h4');
    let bestHeadingIdx = -1;
    let bestHeadingTop = -Infinity;
    headings.forEach((h, idx) => {
      const top = getRelativeOffsetTop(h, container);
      if (top <= threshold && top >= bestHeadingTop) {
        bestHeadingIdx = idx;
        bestHeadingTop = top;
      }
    });
    if (bestHeadingIdx >= 0) {
      snapshot.headingIndex = bestHeadingIdx;
      snapshot.headingOffset = Math.round(scrollTop - bestHeadingTop);
    }
  }

  return snapshot;
}

function computeTargetScrollTop(container, mdRoot, saved) {
  if (!container || !saved) return 0;
  const scrollHeight = Math.max(0, container.scrollHeight || 0);
  const clientHeight = Math.max(0, container.clientHeight || 0);
  const maxScroll = Math.max(0, scrollHeight - clientHeight);
  if (maxScroll <= 0) return 0;
  if ((saved.scrollTop || 0) <= 0 && (saved.scrollRatio || 0) <= 0) return 0;

  const sameWidth = saved.viewportWidth > 0 && Math.abs((container.clientWidth || 0) - saved.viewportWidth) <= 80;
  const similarHeight = saved.scrollHeight > 0 && Math.abs(scrollHeight - saved.scrollHeight) <= 120;
  if (sameWidth && similarHeight) {
    return Math.min(maxScroll, Math.max(0, Math.round(saved.scrollTop)));
  }

  if (mdRoot && saved.anchorId) {
    const escaped = String(saved.anchorId).replace(/\\/g, '\\\\').replace(/"/g, '\\"');
    const anchorEl = mdRoot.querySelector(`[id="${escaped}"]`);
    if (anchorEl) {
      const top = getRelativeOffsetTop(anchorEl, container);
      return Math.min(maxScroll, Math.max(0, Math.round(top + (saved.anchorOffset || 0))));
    }
  }

  if (mdRoot && Number.isInteger(saved.headingIndex) && saved.headingIndex >= 0) {
    const headings = mdRoot.querySelectorAll('h1, h2, h3, h4');
    const targetHeading = headings[saved.headingIndex];
    if (targetHeading) {
      const top = getRelativeOffsetTop(targetHeading, container);
      return Math.min(maxScroll, Math.max(0, Math.round(top + (saved.headingOffset || 0))));
    }
  }

  if (Number.isFinite(saved.scrollRatio) && saved.scrollRatio > 0) {
    return Math.min(maxScroll, Math.max(0, Math.round(saved.scrollRatio * maxScroll)));
  }

  return Math.min(maxScroll, Math.max(0, Math.round(saved.scrollTop || 0)));
}

function captureIframeScrollSnapshot(iframe) {
  if (!iframe) return null;
  try {
    const win = iframe.contentWindow;
    const doc = iframe.contentDocument;
    if (!win || !doc) return null;
    const se = doc.scrollingElement || doc.documentElement || doc.body;
    if (!se) return null;
    const scrollTop = Math.max(0, win.scrollY ?? se.scrollTop ?? 0);
    const scrollHeight = Math.max(0, se.scrollHeight || 0);
    const clientHeight = Math.max(0, win.innerHeight || se.clientHeight || 0);
    const viewportWidth = Math.max(0, win.innerWidth || se.clientWidth || 0);
    const maxScroll = Math.max(0, scrollHeight - clientHeight);
    return {
      scrollTop,
      scrollRatio: maxScroll > 0 ? scrollTop / maxScroll : 0,
      scrollHeight,
      viewportWidth,
    };
  } catch {
    return null;
  }
}

function computeIframeTargetScrollTop(iframe, saved) {
  if (!iframe || !saved) return 0;
  try {
    const win = iframe.contentWindow;
    const doc = iframe.contentDocument;
    const se = doc?.scrollingElement || doc?.documentElement || doc?.body;
    if (!win || !se) return 0;
    const scrollHeight = Math.max(0, se.scrollHeight || 0);
    const clientHeight = Math.max(0, win.innerHeight || se.clientHeight || 0);
    const maxScroll = Math.max(0, scrollHeight - clientHeight);
    if (maxScroll <= 0) return 0;
    if ((saved.scrollTop || 0) <= 0 && (saved.scrollRatio || 0) <= 0) return 0;
    const sameWidth = saved.viewportWidth > 0 && Math.abs((win.innerWidth || se.clientWidth || 0) - saved.viewportWidth) <= 80;
    const similarHeight = saved.scrollHeight > 0 && Math.abs(scrollHeight - saved.scrollHeight) <= 120;
    if (sameWidth && similarHeight) {
      return Math.min(maxScroll, Math.max(0, Math.round(saved.scrollTop)));
    }
    if (Number.isFinite(saved.scrollRatio) && saved.scrollRatio > 0) {
      return Math.min(maxScroll, Math.max(0, Math.round(saved.scrollRatio * maxScroll)));
    }
    return Math.min(maxScroll, Math.max(0, Math.round(saved.scrollTop || 0)));
  } catch {
    return 0;
  }
}

const MD_SNIPPETS = [
  { label: 'H2', insert: '\n## 章節標題\n', title: '插入二級標題' },
  { label: '粗體', wrap: ['**', '**'], title: '粗體強調' },
  { label: '程式碼', wrap: ['`', '`'], title: '行內程式碼' },
  { label: '$ 公式', wrap: ['$', '$'], title: '行內 LaTeX 數學公式' },
  { label: '$$ 區塊公式', insert: '\n$$\n\\sum_{i=1}^{n} x_i\n$$\n', title: '獨立數學公式區塊' },
  { label: 'Mermaid 圖', insert: '\n```mermaid\nflowchart TD\n  A["主題"] --> B["重點 1"]\n  A --> C["重點 2"]\n```\n', title: '插入 Mermaid 流程/知識樹圖' },
  { label: '折疊詳解', insert: '\n<details>\n<summary>點擊展開詳解</summary>\n\n在此填寫解答步驟...\n\n</details>\n', title: '插入可折疊解答區塊' },
];

const ArtifactViewerModal = memo(function ArtifactViewerModal({
  file,
  deliverables = [],
  onClose,
  assetManifestVersion = 0,
  canGoBack = false,
  previousFileTitle = '',
  onNavigateFile,
  onNavigateBack,
  onContentSaved,
  onRequireUnlock,
}) {
  const [isFullscreen, setIsFullscreen] = useState(() => (typeof window !== 'undefined' && window.innerWidth < 768));
  const [rawContent, setRawContent] = useState(file?.initialContent || '');
  const [cloudUrl, setCloudUrl] = useState(null);
  const [desktopOnlyNotice, setDesktopOnlyNotice] = useState(false);
  const [loading, setLoading] = useState(!file?.initialContent);
  const [error, setError] = useState(null);
  const [restoredProgressPct, setRestoredProgressPct] = useState(null);
  const contentBodyRef = useRef(null);
  const htmlIframeRef = useRef(null);
  const iframeCleanupRef = useRef(null);
  const markdownContainerRef = useRef(null);
  const editorTextareaRef = useRef(null);
  const hasRestoredScrollRef = useRef(false);
  const isRestoringScrollRef = useRef(false);
  const initialHashConsumedRef = useRef(false);
  const latestScrollSnapshotRef = useRef(null);
  const scrollSaveTimerRef = useRef(null);
  const restoredBadgeTimerRef = useRef(null);
  const [htmlBridgeToken] = useState(() => createHtmlBridgeToken());
  const pendingRemoteScrollRef = useRef(null);
  const htmlSyncBadgeTimerRef = useRef(null);
  const htmlSyncBadgeSeqRef = useRef(0);

  // Edit mode state
  const filePath = file?.path || '';
  const lowerPath = String(filePath).toLowerCase();
  const normalizedHtmlKey = normalizeHtmlStateKey(filePath);
  const isHtml = lowerPath.endsWith('.html') || lowerPath.endsWith('.htm');
  const isMd = lowerPath.endsWith('.md');
  const isPdf = lowerPath.endsWith('.pdf');
  const isImage = /\.(png|jpe?g|webp|svg|gif)$/.test(lowerPath);
  const isEditableText = isMd || isHtml || lowerPath.endsWith('.txt') || lowerPath.endsWith('.json');
  const isElectron = Boolean(window.electronAPI?.isElectron);

  const [htmlBridgeSeed, setHtmlBridgeSeed] = useState(() => {
    if (!isHtml || !filePath) {
      return { revision: 0, entries: {}, hasRecord: false };
    }
    const rec = getHtmlStateRecord(filePath);
    return {
      revision: 0,
      entries: rec?.entries || {},
      hasRecord: Boolean(rec),
    };
  });
  const lastIframeEntriesJsonRef = useRef(canonicalizeHtmlEntries(htmlBridgeSeed.entries));
  const [htmlSyncBadge, setHtmlSyncBadge] = useState(null);

  const [isEditing, setIsEditing] = useState(() => Boolean(file?.startInEditMode && isEditableText));
  const [editPaneMode, setEditPaneMode] = useState(() =>
    typeof window !== 'undefined' && window.innerWidth >= 900 ? 'split' : 'edit'
  ); // 'split' | 'edit' | 'preview'
  const [editDraft, setEditDraft] = useState(file?.initialContent || '');
  const [debouncedPreviewText, setDebouncedPreviewText] = useState(file?.initialContent || '');
  const [isSaving, setIsSaving] = useState(false);
  const [saveFeedback, setSaveFeedback] = useState('');
  const [saveError, setSaveError] = useState('');
  const [dirtyConfirmAction, setDirtyConfirmAction] = useState(null); // null | 'close' | 'exit-edit'

  const isDirty = isEditing && editDraft !== rawContent;

  const resolvedCloudUrl = useMemo(() => {
    void assetManifestVersion;
    return getCloudAssetUrl(file.path);
  }, [file.path, assetManifestVersion]);

  const captureLiveScrollSnapshot = useCallback(() => {
    if (isEditing || isPdf || isImage) return null;
    const snap = isHtml
      ? captureIframeScrollSnapshot(htmlIframeRef.current)
      : captureContainerScrollSnapshot(contentBodyRef.current, isMd ? markdownContainerRef.current : null);
    if (snap) {
      latestScrollSnapshotRef.current = snap;
    }
    return snap;
  }, [isEditing, isPdf, isImage, isHtml, isMd]);

  const showHtmlSyncBadge = useCallback((badge, autoHideMs = 0) => {
    if (htmlSyncBadgeTimerRef.current) {
      window.clearTimeout(htmlSyncBadgeTimerRef.current);
      htmlSyncBadgeTimerRef.current = null;
    }
    setHtmlSyncBadge(badge);
    if (badge && autoHideMs > 0) {
      htmlSyncBadgeTimerRef.current = window.setTimeout(() => {
        setHtmlSyncBadge(null);
        htmlSyncBadgeTimerRef.current = null;
      }, autoHideMs);
    }
  }, []);

  const persistCurrentScrollPosition = useCallback((immediateCloud = true) => {
    if (isHtml && immediateCloud) {
      flushHtmlStatesToCloud();
    }
    if (!filePath || !hasRestoredScrollRef.current) return;
    if (scrollSaveTimerRef.current) {
      window.clearTimeout(scrollSaveTimerRef.current);
      scrollSaveTimerRef.current = null;
    }
    const snap = captureLiveScrollSnapshot() || latestScrollSnapshotRef.current;
    if (snap) {
      saveReadingPosition(filePath, snap, { immediateCloud });
    }
  }, [isHtml, filePath, captureLiveScrollSnapshot]);

  const showRestoredIndicator = useCallback((ratio) => {
    if (restoredBadgeTimerRef.current) {
      window.clearTimeout(restoredBadgeTimerRef.current);
    }
    const pct = Math.min(100, Math.max(1, Math.round((Number(ratio) || 0) * 100)));
    setRestoredProgressPct(pct);
    restoredBadgeTimerRef.current = window.setTimeout(() => {
      setRestoredProgressPct(null);
      restoredBadgeTimerRef.current = null;
    }, 4200);
  }, []);

  const handleScrollToTop = useCallback(() => {
    setRestoredProgressPct(null);
    if (isHtml && htmlIframeRef.current?.contentWindow) {
      try {
        htmlIframeRef.current.contentWindow.scrollTo({ top: 0, behavior: 'smooth' });
      } catch {}
    } else if (contentBodyRef.current) {
      contentBodyRef.current.scrollTo({ top: 0, behavior: 'smooth' });
    }
    const zeroSnap = {
      scrollTop: 0,
      scrollRatio: 0,
      scrollHeight: contentBodyRef.current?.scrollHeight || latestScrollSnapshotRef.current?.scrollHeight || 0,
      viewportWidth: contentBodyRef.current?.clientWidth || latestScrollSnapshotRef.current?.viewportWidth || 0,
    };
    latestScrollSnapshotRef.current = zeroSnap;
    if (filePath) {
      saveReadingPosition(filePath, zeroSnap, { immediateCloud: true });
    }
  }, [isHtml, filePath]);

  const handleRequestClose = () => {
    if (isDirty) {
      setDirtyConfirmAction('close');
      return;
    }
    persistCurrentScrollPosition(true);
    onClose();
  };

  const { dialogRef: viewerDialogRef } = useModalA11y({
    isOpen: true,
    onClose: handleRequestClose,
    disabled: Boolean(dirtyConfirmAction),
  });

  const handleSaveEdit = useCallback(async () => {
    if (!isEditableText || isSaving) return;
    setIsSaving(true);
    setSaveError('');
    setSaveFeedback('');

    try {
      let savedSomewhere = false;

      // 1. Electron 桌面端直接寫入本機硬碟 + 背景增量上雲
      if (isElectron && window.electronAPI?.writeFileContent) {
        const res = await window.electronAPI.writeFileContent({
          relativePath: file.path,
          content: editDraft,
        });
        if (!res?.success) {
          setSaveError(res?.error || '寫入本機檔案失敗');
          return;
        }
        savedSomewhere = true;
        window.electronAPI?.syncCloudAssets?.({ singleFile: file.path }).catch(() => {});
      } else {
        // 2. Web / iPad / 手機端：上傳至 Supabase Storage
        const cfg = getResolvedCloudConfig();
        if (!cfg.configured) {
          setSaveError('尚未設定 Supabase 雲端連線，無法於網頁端儲存修改');
          return;
        }
        const upRes = await uploadTextAssetToCloud(
          editDraft,
          file.path,
          (nextManifest) => pushCloudDoc(SYNC_KEYS.ASSET_MANIFEST, nextManifest, { immediate: true })
        );
        if (!upRes?.success) {
          if (upRes?.authRequired) onRequireUnlock?.();
          setSaveError(upRes?.error || '雲端儲存失敗，請先解鎖編輯權限');
          return;
        }
        savedSomewhere = true;
      }

      if (savedSomewhere) {
        setRawContent(editDraft);
        setDebouncedPreviewText(editDraft);
        setSaveFeedback(isElectron ? '已儲存本機檔案並自動同步上雲' : '已儲存並同步至雲端');
        onContentSaved?.(file, editDraft);
        window.setTimeout(() => setSaveFeedback(''), 2600);
      }
    } finally {
      setIsSaving(false);
    }
  }, [isEditableText, isSaving, isElectron, file, editDraft, onContentSaved, onRequireUnlock]);

  useEffect(() => {
    const handleKeyDown = (e) => {
      if (isEditing && (e.ctrlKey || e.metaKey) && e.key.toLowerCase() === 's') {
        e.preventDefault();
        handleSaveEdit();
      }
    };
    window.addEventListener('keydown', handleKeyDown);
    return () => window.removeEventListener('keydown', handleKeyDown);
  }, [isEditing, handleSaveEdit]);

  // Debounce live preview while editing so KaTeX & Mermaid stay responsive
  useEffect(() => {
    if (!isEditing) return undefined;
    const timer = window.setTimeout(() => {
      setDebouncedPreviewText(editDraft);
    }, 240);
    return () => window.clearTimeout(timer);
  }, [isEditing, editDraft]);

  useEffect(() => {
    let isMounted = true;
    if (file?.initialContent) {
      return () => { isMounted = false; };
    }

    async function loadContent() {
      try {
        if (isMounted) setCloudUrl(resolvedCloudUrl);

        if (isPdf || isImage) {
          if (isElectron || resolvedCloudUrl) {
            if (isMounted) setLoading(false);
            return;
          }
          if (isMounted) {
            setDesktopOnlyNotice(true);
            setLoading(false);
          }
          return;
        }

        // 1. Electron 優先讀本機，若無則回退雲端
        if (window.electronAPI?.readFileContent) {
          const res = await window.electronAPI.readFileContent(file.path);
          if (res?.success) {
            if (isMounted) {
              setRawContent(res.content);
              setEditDraft(res.content);
              setDebouncedPreviewText(res.content);
              setLoading(false);
            }
            return;
          }
          if (resolvedCloudUrl) {
            const cloudRes = await fetchCloudAssetText(file.path);
            if (cloudRes.success) {
              if (isMounted) {
                setRawContent(cloudRes.content);
                setEditDraft(cloudRes.content);
                setDebouncedPreviewText(cloudRes.content);
                setLoading(false);
              }
              return;
            }
          }
          if (isMounted) {
            setError(res?.error || '無法讀取檔案內容');
            setLoading(false);
          }
          return;
        }

        // 2. Web / iOS / iPadOS：從 Supabase Storage 載入
        if (resolvedCloudUrl) {
          const cloudRes = await fetchCloudAssetText(file.path);
          if (cloudRes.success) {
            if (isMounted) {
              setRawContent(cloudRes.content);
              setEditDraft(cloudRes.content);
              setDebouncedPreviewText(cloudRes.content);
              setLoading(false);
            }
            return;
          }
          if (isMounted) {
            setError(cloudRes.error || '讀取雲端檔案失敗');
            setLoading(false);
          }
          return;
        }

        // 3. Reference 原始大檔提示或靜態路徑備援
        if (isReferencePath(file.path)) {
          if (isMounted) {
            setDesktopOnlyNotice(true);
            setLoading(false);
          }
          return;
        }

        try {
          const res = await fetch(`./${String(file.path).replace(/^\/+/, '')}`);
          if (res.ok) {
            const text = await res.text();
            if (!text.trimStart().startsWith('<!doctype html') || isHtml) {
              if (isMounted) {
                setRawContent(text);
                setEditDraft(text);
                setDebouncedPreviewText(text);
                setLoading(false);
              }
              return;
            }
          }
        } catch {}

        if (isMounted) {
          setDesktopOnlyNotice(true);
          setLoading(false);
        }
      } catch (err) {
        if (isMounted) {
          setError(err?.message || '載入內容時發生異常');
          setLoading(false);
        }
      }
    }

    loadContent();
    return () => { isMounted = false; };
  }, [file.path, file.title, file?.initialContent, isPdf, isImage, isHtml, isElectron, resolvedCloudUrl]);

  const activeTextForPreview = isEditing ? debouncedPreviewText : rawContent;

  const renderedMarkdown = useMemo(() => {
    if (!isMd || !activeTextForPreview) return '';
    try {
      return renderMarkdownWithKatex(activeTextForPreview);
    } catch {
      return `<pre>${activeTextForPreview}</pre>`;
    }
  }, [isMd, activeTextForPreview]);

  const handleInsertSnippet = (snippet) => {
    const el = editorTextareaRef.current;
    if (!el) return;
    const start = el.selectionStart;
    const end = el.selectionEnd;
    const before = editDraft.slice(0, start);
    const selected = editDraft.slice(start, end);
    const after = editDraft.slice(end);
    let nextText = editDraft;
    let nextCursor = start;

    if (snippet.wrap) {
      const [prefix, suffix] = snippet.wrap;
      nextText = `${before}${prefix}${selected || '內容'}${suffix}${after}`;
      nextCursor = start + prefix.length + (selected || '內容').length;
    } else if (snippet.insert) {
      nextText = `${before}${snippet.insert}${after}`;
      nextCursor = start + snippet.insert.length;
    }
    setEditDraft(nextText);
    window.requestAnimationFrame(() => {
      el.focus();
      el.setSelectionRange(nextCursor, nextCursor);
    });
  };

  const scrollToAnchor = useCallback((hash, rawHash = '') => {
    const candidates = Array.from(new Set([hash, rawHash].filter(Boolean)));
    if (candidates.length === 0) return;

    const root = markdownContainerRef.current;
    const escapeAttr = (val) => String(val).replace(/\\/g, '\\\\').replace(/"/g, '\\"');

    for (const id of candidates) {
      const escaped = escapeAttr(id);
      const targetEl = root?.querySelector(`[id="${escaped}"]`)
        || root?.querySelector(`[name="${escaped}"]`)
        || document.getElementById(id)
        || document.querySelector(`[name="${escaped}"]`)
        || document.querySelector(`a[id="${escaped}"]`);
      if (targetEl) {
        targetEl.scrollIntoView({ behavior: 'smooth', block: 'start' });
        return;
      }
    }
  }, []);

  useEffect(() => {
    if (loading || !isMd || !renderedMarkdown || !file?.initialHash || initialHashConsumedRef.current) return undefined;
    initialHashConsumedRef.current = true;
    hasRestoredScrollRef.current = true;
    const rafId = window.requestAnimationFrame(() => {
      scrollToAnchor(file.initialHash);
    });
    return () => window.cancelAnimationFrame(rafId);
  }, [loading, isMd, renderedMarkdown, file?.initialHash, scrollToAnchor]);

  // Restore saved reading scroll position for Markdown & plain-text files (with Mermaid layout stabilization)
  useEffect(() => {
    if (loading || desktopOnlyNotice || error || isEditing || isHtml || isPdf || isImage) return undefined;
    if (file?.initialHash && !initialHashConsumedRef.current) return undefined;

    const container = contentBodyRef.current;
    if (!container || !filePath) {
      hasRestoredScrollRef.current = true;
      return undefined;
    }

    const saved = getReadingPosition(filePath);
    if (!saved || ((saved.scrollTop || 0) <= 0 && (saved.scrollRatio || 0) <= 0)) {
      hasRestoredScrollRef.current = true;
      return undefined;
    }

    let cancelled = false;
    let userInteracted = false;
    let resizeObserver = null;
    isRestoringScrollRef.current = true;

    const stopStabilizing = () => {
      userInteracted = true;
      isRestoringScrollRef.current = false;
      if (resizeObserver) {
        resizeObserver.disconnect();
        resizeObserver = null;
      }
    };

    const applySavedPosition = (emitIndicator = false) => {
      if (cancelled || userInteracted || !contentBodyRef.current) return;
      const el = contentBodyRef.current;
      const mdRoot = isMd ? markdownContainerRef.current : null;
      const target = computeTargetScrollTop(el, mdRoot, saved);
      isRestoringScrollRef.current = true;
      el.scrollTop = target;
      const snap = captureContainerScrollSnapshot(el, mdRoot);
      if (snap) latestScrollSnapshotRef.current = snap;
      hasRestoredScrollRef.current = true;
      if (emitIndicator && target > 40) {
        showRestoredIndicator(snap?.scrollRatio ?? saved.scrollRatio);
      }
      window.requestAnimationFrame(() => {
        if (!cancelled) isRestoringScrollRef.current = false;
      });
    };

    container.addEventListener('wheel', stopStabilizing, { passive: true });
    container.addEventListener('touchstart', stopStabilizing, { passive: true });
    container.addEventListener('pointerdown', stopStabilizing, { passive: true });
    window.addEventListener('keydown', stopStabilizing, { passive: true });

    let raf2 = null;
    const raf1 = window.requestAnimationFrame(() => {
      if (cancelled) return;
      applySavedPosition(true);
      raf2 = window.requestAnimationFrame(() => {
        applySavedPosition(false);
      });
    });

    // Keep restored section stable while async Mermaid SVGs / images expand document height
    if (typeof ResizeObserver !== 'undefined' && isMd && markdownContainerRef.current) {
      resizeObserver = new ResizeObserver(() => {
        if (!cancelled && !userInteracted) {
          applySavedPosition(false);
        }
      });
      resizeObserver.observe(markdownContainerRef.current);
    }

    const settleTimer = window.setTimeout(() => {
      isRestoringScrollRef.current = false;
      if (resizeObserver) {
        resizeObserver.disconnect();
        resizeObserver = null;
      }
    }, 1800);

    return () => {
      cancelled = true;
      isRestoringScrollRef.current = false;
      window.cancelAnimationFrame(raf1);
      if (raf2) window.cancelAnimationFrame(raf2);
      window.clearTimeout(settleTimer);
      if (resizeObserver) resizeObserver.disconnect();
      container.removeEventListener('wheel', stopStabilizing);
      container.removeEventListener('touchstart', stopStabilizing);
      container.removeEventListener('pointerdown', stopStabilizing);
      window.removeEventListener('keydown', stopStabilizing);
    };
  }, [loading, desktopOnlyNotice, error, isEditing, isHtml, isPdf, isImage, isMd, filePath, file?.initialHash, renderedMarkdown, showRestoredIndicator]);

  // Passive scroll tracking for Markdown & plain-text container
  useEffect(() => {
    if (loading || desktopOnlyNotice || error || isEditing || isHtml || isPdf || isImage) return undefined;
    const container = contentBodyRef.current;
    if (!container || !filePath) return undefined;

    const handleScroll = () => {
      if (isRestoringScrollRef.current || !hasRestoredScrollRef.current) return;
      const snap = captureContainerScrollSnapshot(container, isMd ? markdownContainerRef.current : null);
      if (!snap) return;
      latestScrollSnapshotRef.current = snap;
      if (scrollSaveTimerRef.current) window.clearTimeout(scrollSaveTimerRef.current);
      scrollSaveTimerRef.current = window.setTimeout(() => {
        scrollSaveTimerRef.current = null;
        saveReadingPosition(filePath, snap, { immediateCloud: false });
      }, 280);
    };

    container.addEventListener('scroll', handleScroll, { passive: true });
    return () => {
      container.removeEventListener('scroll', handleScroll);
    };
  }, [loading, desktopOnlyNotice, error, isEditing, isHtml, isPdf, isImage, isMd, filePath]);

  const bridgedHtmlSrcDoc = useMemo(() => {
    if (!isHtml || !rawContent) return '';
    if (!normalizedHtmlKey) return rawContent;
    return injectHtmlStateBridge(rawContent, {
      fileKey: normalizedHtmlKey,
      channelToken: htmlBridgeToken,
      initialEntries: htmlBridgeSeed.entries,
      hasPersistedRecord: htmlBridgeSeed.hasRecord,
    });
  }, [isHtml, rawContent, normalizedHtmlKey, htmlBridgeToken, htmlBridgeSeed]);

  // Receive interactive state changes from the sandboxed HTML iframe via postMessage
  useEffect(() => {
    if (!isHtml || !normalizedHtmlKey) return undefined;

    const handleMessage = (ev) => {
      const iframeWin = htmlIframeRef.current?.contentWindow;
      if (!iframeWin || ev.source !== iframeWin) return;
      const data = ev.data;
      if (!data || data.type !== 'tc-html-state-change') return;
      if (data.token !== htmlBridgeToken) return;
      if (normalizeHtmlStateKey(data.fileKey) !== normalizedHtmlKey) return;

      lastIframeEntriesJsonRef.current = canonicalizeHtmlEntries(data.entries);
      const res = saveHtmlState(filePath, data.entries, { immediateCloud: false });
      if (!res.saved) {
        showHtmlSyncBadge({ tone: 'pink', text: res.error || '互動紀錄保存失敗' }, 4500);
        return;
      }
      if (res.promise) {
        const seq = ++htmlSyncBadgeSeqRef.current;
        showHtmlSyncBadge({ tone: 'blue', text: '進度已存，同步中…' });
        res.promise.then((cloudRes) => {
          if (htmlSyncBadgeSeqRef.current !== seq) return;
          if (cloudRes?.success) {
            showHtmlSyncBadge({ tone: 'green', text: '進度已同步雲端' }, 2600);
          } else if (cloudRes?.authRequired) {
            showHtmlSyncBadge({ tone: 'amber', text: '本機已存 · 解鎖雲端同步', clickable: true });
          } else if (cloudRes?.offline) {
            showHtmlSyncBadge({ tone: 'amber', text: '本機已存 · 離線待同步' });
          } else if (cloudRes?.unconfigured) {
            showHtmlSyncBadge({ tone: 'green', text: '進度已儲存本機' }, 2600);
          } else if (cloudRes?.error) {
            showHtmlSyncBadge({ tone: 'amber', text: '本機已存 · 雲端同步失敗' }, 4500);
          } else {
            showHtmlSyncBadge(null);
          }
        });
      }
    };

    window.addEventListener('message', handleMessage);
    return () => window.removeEventListener('message', handleMessage);
  }, [isHtml, normalizedHtmlKey, htmlBridgeToken, filePath, showHtmlSyncBadge]);

  // Apply newer interactive HTML state pushed from other devices / startup cloud pull
  useEffect(() => {
    if (!isHtml || !normalizedHtmlKey) return undefined;

    return subscribeHtmlStateUpdates((updatedKeys) => {
      if (!updatedKeys.includes(normalizedHtmlKey)) return;
      const remoteRec = getHtmlStateRecord(filePath);
      const remoteEntries = remoteRec?.entries || {};
      const nextJson = canonicalizeHtmlEntries(remoteEntries);
      if (nextJson === lastIframeEntriesJsonRef.current) return;

      lastIframeEntriesJsonRef.current = nextJson;
      if (!isEditing && htmlIframeRef.current) {
        const snap = captureIframeScrollSnapshot(htmlIframeRef.current);
        if (snap) pendingRemoteScrollRef.current = snap;
      }
      setHtmlBridgeSeed((prev) => ({
        revision: prev.revision + 1,
        entries: remoteEntries,
        hasRecord: Boolean(remoteRec),
      }));
      if (!isEditing) {
        showHtmlSyncBadge({ tone: 'blue', text: '已同步雲端作答進度' }, 3600);
      }
    });
  }, [isHtml, normalizedHtmlKey, filePath, isEditing, showHtmlSyncBadge]);

  // Save reading position on browser tab hide/unload and component unmount
  useEffect(() => {
    const handleBeforeUnload = () => {
      persistCurrentScrollPosition(true);
    };
    const handleVisibilityChange = () => {
      if (document.visibilityState === 'hidden') {
        persistCurrentScrollPosition(true);
      }
    };
    window.addEventListener('beforeunload', handleBeforeUnload);
    window.addEventListener('pagehide', handleBeforeUnload);
    document.addEventListener('visibilitychange', handleVisibilityChange);
    return () => {
      window.removeEventListener('beforeunload', handleBeforeUnload);
      window.removeEventListener('pagehide', handleBeforeUnload);
      document.removeEventListener('visibilitychange', handleVisibilityChange);
      if (restoredBadgeTimerRef.current) {
        window.clearTimeout(restoredBadgeTimerRef.current);
      }
      if (htmlSyncBadgeTimerRef.current) {
        window.clearTimeout(htmlSyncBadgeTimerRef.current);
      }
      if (iframeCleanupRef.current) {
        iframeCleanupRef.current();
        iframeCleanupRef.current = null;
      }
      persistCurrentScrollPosition(true);
    };
  }, [persistCurrentScrollPosition]);

  // Restore & track scroll position for same-origin HTML srcDoc iframes
  const handleHtmlIframeLoad = useCallback(() => {
    if (iframeCleanupRef.current) {
      iframeCleanupRef.current();
      iframeCleanupRef.current = null;
    }
    const iframe = htmlIframeRef.current;
    if (!iframe || !filePath) {
      hasRestoredScrollRef.current = true;
      return;
    }

    try {
      const win = iframe.contentWindow;
      if (!win) {
        hasRestoredScrollRef.current = true;
        return;
      }

      const remoteReloadScroll = pendingRemoteScrollRef.current;
      pendingRemoteScrollRef.current = null;
      const saved = remoteReloadScroll || getReadingPosition(filePath);
      if (saved && ((saved.scrollTop || 0) > 0 || (saved.scrollRatio || 0) > 0)) {
        isRestoringScrollRef.current = true;
        const applyIframeRestore = (emitIndicator = false) => {
          const target = computeIframeTargetScrollTop(iframe, saved);
          win.scrollTo(0, target);
          const snap = captureIframeScrollSnapshot(iframe);
          if (snap) latestScrollSnapshotRef.current = snap;
          hasRestoredScrollRef.current = true;
          if (emitIndicator && target > 40) {
            showRestoredIndicator(snap?.scrollRatio ?? saved.scrollRatio);
          }
          window.requestAnimationFrame(() => {
            isRestoringScrollRef.current = false;
          });
        };
        window.requestAnimationFrame(() => applyIframeRestore(!remoteReloadScroll));
        const settleId = window.setTimeout(() => {
          if (htmlIframeRef.current === iframe) {
            const cur = captureIframeScrollSnapshot(iframe);
            if (cur && Math.abs(cur.scrollTop - computeIframeTargetScrollTop(iframe, saved)) > 40) {
              applyIframeRestore(false);
            }
          }
        }, 180);
        iframe._tcSettleId = settleId;
      } else {
        hasRestoredScrollRef.current = true;
      }

      const onIframeScroll = () => {
        if (isRestoringScrollRef.current || !hasRestoredScrollRef.current) return;
        const snap = captureIframeScrollSnapshot(iframe);
        if (!snap) return;
        latestScrollSnapshotRef.current = snap;
        if (scrollSaveTimerRef.current) window.clearTimeout(scrollSaveTimerRef.current);
        scrollSaveTimerRef.current = window.setTimeout(() => {
          scrollSaveTimerRef.current = null;
          saveReadingPosition(filePath, snap, { immediateCloud: false });
        }, 280);
      };

      win.addEventListener('scroll', onIframeScroll, { passive: true });
      iframeCleanupRef.current = () => {
        if (iframe._tcSettleId) {
          window.clearTimeout(iframe._tcSettleId);
          iframe._tcSettleId = null;
        }
        try {
          win.removeEventListener('scroll', onIframeScroll);
        } catch {}
      };
    } catch {
      hasRestoredScrollRef.current = true;
    }
  }, [filePath, showRestoredIndicator]);

  const handleContentClick = (e) => {
    const link = e.target.closest('a');
    if (!link) return;
    e.preventDefault();

    const href = link.getAttribute('href') || link.getAttribute('xlink:href');
    const resolved = resolveMarkdownLink(href, file?.path);

    if (resolved.type === 'anchor') {
      scrollToAnchor(resolved.hash, resolved.rawHash);
      return;
    }

    if (resolved.type === 'external') {
      openExternalUrl(resolved.url);
      return;
    }

    if (resolved.type === 'workspace-file') {
      if (normalizeWorkspacePath(resolved.path) === normalizeWorkspacePath(file?.path)) {
        if (resolved.hash) {
          scrollToAnchor(resolved.hash);
        }
        return;
      }

      if (isExternallyOpenedBinary(resolved.path) && isElectron && window.electronAPI?.openExternalPath) {
        window.electronAPI.openExternalPath(resolved.path);
        return;
      }

      const targetFile = buildViewerFileFromPath(resolved.path, deliverables, file?.course, resolved.hash);
      if (isDirty) {
        setDirtyConfirmAction({ type: 'navigate', targetFile });
        return;
      }

      if (onNavigateFile) {
        persistCurrentScrollPosition(true);
        onNavigateFile(targetFile);
      } else if (isElectron && window.electronAPI?.openExternalPath) {
        window.electronAPI.openExternalPath(resolved.path);
      }
    }
  };

  const handleOpenExternal = () => {
    if (window.electronAPI?.openExternalPath) {
      window.electronAPI.openExternalPath(file.path);
    } else if (cloudUrl) {
      window.open(cloudUrl, '_blank', 'noopener,noreferrer');
    }
  };

  const handleShowInFolder = () => {
    if (window.electronAPI?.showItemInFolder) {
      window.electronAPI.showItemInFolder(file.path);
    }
  };

  const handleEnterEdit = () => {
    persistCurrentScrollPosition(true);
    hasRestoredScrollRef.current = false;
    setRestoredProgressPct(null);
    setEditDraft(rawContent);
    setSaveError('');
    setSaveFeedback('');
    setIsEditing(true);
  };

  const refreshHtmlBridgeSeed = useCallback(() => {
    if (!isHtml || !normalizedHtmlKey) return;
    const rec = getHtmlStateRecord(filePath);
    lastIframeEntriesJsonRef.current = canonicalizeHtmlEntries(rec?.entries || {});
    setHtmlBridgeSeed((prev) => ({
      revision: prev.revision + 1,
      entries: rec?.entries || {},
      hasRecord: Boolean(rec),
    }));
  }, [isHtml, normalizedHtmlKey, filePath]);

  const handleExitEdit = () => {
    if (isDirty) {
      setDirtyConfirmAction('exit-edit');
      return;
    }
    refreshHtmlBridgeSeed();
    setEditDraft(rawContent);
    setSaveError('');
    setIsEditing(false);
  };

  const canEditNow = isEditableText && !loading && !desktopOnlyNotice && !error;

  return (
    <div className="viewer-modal-overlay">
      <div
        ref={viewerDialogRef}
        role="dialog"
        aria-modal="true"
        aria-label={file.title || '檔案檢視器'}
        tabIndex={-1}
        className={`viewer-modal-container ${isFullscreen || isEditing ? 'fullscreen' : ''}`}
      >
        {/* Modal Toolbar */}
        <div className="viewer-toolbar">
          <div className="viewer-file-info">
            {canGoBack && onNavigateBack && (
              <button
                type="button"
                className="btn btn-secondary btn-icon-circle"
                onClick={() => {
                  if (isDirty) {
                    setDirtyConfirmAction({ type: 'back' });
                    return;
                  }
                  persistCurrentScrollPosition(true);
                  onNavigateBack();
                }}
                title={previousFileTitle ? `返回「${previousFileTitle}」` : '返回上一份文件'}
                aria-label={previousFileTitle ? `返回「${previousFileTitle}」` : '返回上一份文件'}
                style={{ width: 32, height: 32, flexShrink: 0 }}
              >
                <ArrowLeft size={16} />
              </button>
            )}
            <div className="vault-icon-badge" style={{ width: 34, height: 34 }}>
              {isHtml ? <Code size={18} /> : isPdf ? <BookOpen size={18} /> : isImage ? <ImageIcon size={18} /> : <FileText size={18} />}
            </div>
            <div style={{ minWidth: 0 }}>
              <div style={{ display: 'flex', alignItems: 'center', gap: '8px' }}>
                <div className="viewer-file-title" title={file.title}>{file.title}</div>
                {isDirty && (
                  <span className="badge-chip badge-amber" style={{ fontSize: '0.68rem' }}>未儲存</span>
                )}
                {saveFeedback && (
                  <span className="badge-chip badge-green" style={{ fontSize: '0.68rem' }}>
                    <Check size={11} /> {saveFeedback}
                  </span>
                )}
                {htmlSyncBadge && !isEditing && (
                  htmlSyncBadge.clickable ? (
                    <button
                      type="button"
                      className={`badge-chip badge-${htmlSyncBadge.tone}`}
                      style={{ fontSize: '0.68rem', border: 'none', cursor: 'pointer' }}
                      onClick={() => onRequireUnlock?.()}
                      title="點擊輸入密碼解鎖跨裝置雲端同步"
                    >
                      {htmlSyncBadge.text}
                    </button>
                  ) : (
                    <span className={`badge-chip badge-${htmlSyncBadge.tone}`} style={{ fontSize: '0.68rem' }}>
                      {htmlSyncBadge.text}
                    </span>
                  )
                )}
                {restoredProgressPct !== null && !isEditing && (
                  <span
                    className="badge-chip badge-blue"
                    style={{ fontSize: '0.68rem', display: 'inline-flex', alignItems: 'center', gap: '5px' }}
                    title="已自動還原至上次關閉時的閱讀位置"
                  >
                    <Bookmark size={11} /> 續讀 {restoredProgressPct}%
                    <button
                      type="button"
                      onClick={handleScrollToTop}
                      style={{
                        background: 'transparent',
                        border: 'none',
                        color: 'inherit',
                        cursor: 'pointer',
                        padding: '0 2px',
                        display: 'inline-flex',
                        alignItems: 'center',
                        gap: '2px',
                        fontSize: '0.68rem',
                        fontWeight: 700,
                        textDecoration: 'underline',
                      }}
                      title="回到檔案頂部"
                    >
                      <ArrowUpToLine size={11} /> 頂部
                    </button>
                  </span>
                )}
              </div>
              <div style={{ fontSize: '0.74rem', color: 'var(--text-muted)', overflow: 'hidden', textOverflow: 'ellipsis', whiteSpace: 'nowrap' }}>
                {file.course || 'Study-space'} · <code>{file.path}</code>
              </div>
            </div>
          </div>

          <div style={{ display: 'flex', alignItems: 'center', gap: '8px', flexShrink: 0, flexWrap: 'wrap' }}>
            {canEditNow && !isEditing && (
              <button
                type="button"
                className="btn btn-primary btn-sm"
                onClick={handleEnterEdit}
                title="直接編輯此檔案內容並同步本機與雲端"
              >
                <Edit3 size={14} /> <span>編輯內容</span>
              </button>
            )}

            {isEditing && (
              <>
                <SlidingContainer
                  className="nav-pills"
                  activeKey={editPaneMode}
                  indicatorClassName="sliding-pill-indicator pill-slider"
                  style={{ padding: '2px' }}
                >
                  <button
                    type="button"
                    className={`nav-pill-btn ${editPaneMode === 'split' ? 'active' : ''}`}
                    onClick={() => setEditPaneMode('split')}
                    style={{ fontSize: '0.74rem', padding: '0.28rem 0.6rem' }}
                    title="左右分割即時預覽"
                  >
                    <Columns2 size={13} /> 分割
                  </button>
                  <button
                    type="button"
                    className={`nav-pill-btn ${editPaneMode === 'edit' ? 'active' : ''}`}
                    onClick={() => setEditPaneMode('edit')}
                    style={{ fontSize: '0.74rem', padding: '0.28rem 0.6rem' }}
                    title="純程式碼/Markdown 編輯"
                  >
                    <Edit3 size={13} /> 編輯
                  </button>
                  <button
                    type="button"
                    className={`nav-pill-btn ${editPaneMode === 'preview' ? 'active' : ''}`}
                    onClick={() => setEditPaneMode('preview')}
                    style={{ fontSize: '0.74rem', padding: '0.28rem 0.6rem' }}
                    title="全畫面預覽"
                  >
                    <Eye size={13} /> 預覽
                  </button>
                </SlidingContainer>

                <button
                  type="button"
                  className="btn btn-primary btn-sm"
                  onClick={handleSaveEdit}
                  disabled={isSaving || !isDirty}
                  title="儲存檔案變更 (Ctrl+S)"
                >
                  <Save size={14} /> <span>{isSaving ? '儲存中...' : '儲存 (Ctrl+S)'}</span>
                </button>

                <button
                  type="button"
                  className="btn btn-secondary btn-sm"
                  onClick={handleExitEdit}
                  disabled={isSaving}
                >
                  完成編輯
                </button>
              </>
            )}

            {!isEditing && (
              isElectron ? (
                <>
                  <button
                    className="btn btn-secondary btn-sm"
                    onClick={handleOpenExternal}
                    title="使用系統預設軟體開啟"
                  >
                    <ExternalLink size={14} /> <span className="hide-on-mobile">外部開啟</span>
                  </button>
                  <button
                    className="btn btn-secondary btn-sm"
                    onClick={handleShowInFolder}
                    title="在 Windows 檔案總管中標記"
                  >
                    <FolderOpen size={14} /> <span className="hide-on-mobile">檔案總管</span>
                  </button>
                </>
              ) : cloudUrl ? (
                <button
                  className="btn btn-secondary btn-sm"
                  onClick={handleOpenExternal}
                  title="在新分頁開啟原始檔案（iOS PDF / 背誦卡推薦）"
                >
                  <ExternalLink size={14} /> <span>新分頁開啟</span>
                </button>
              ) : null
            )}

            <button
              type="button"
              className="btn btn-secondary btn-icon-circle hide-on-mobile"
              onClick={() => setIsFullscreen(!isFullscreen)}
              title={isFullscreen ? '還原視窗' : '全螢幕檢視'}
              aria-label={isFullscreen ? '還原視窗' : '全螢幕檢視'}
              style={{ width: 34, height: 34 }}
            >
              {isFullscreen ? <Minimize2 size={16} /> : <Maximize2 size={16} />}
            </button>

            <button
              type="button"
              className="btn btn-secondary btn-icon-circle"
              onClick={handleRequestClose}
              title="關閉"
              aria-label="關閉檔案檢視器"
              style={{ width: 34, height: 34 }}
            >
              <X size={18} />
            </button>
          </div>
        </div>

        {/* Save error bar */}
        {saveError && (
          <div style={{ padding: '8px 16px', background: 'rgba(225, 29, 72, 0.1)', color: 'var(--accent-danger)', fontSize: '0.8rem', fontWeight: 600, display: 'flex', alignItems: 'center', gap: '6px', borderBottom: '1px solid rgba(225, 29, 72, 0.25)' }}>
            <AlertCircle size={14} /> <span>{saveError}</span>
          </div>
        )}

        {/* Markdown quick formatting toolbar while editing */}
        {isEditing && isMd && editPaneMode !== 'preview' && (
          <div className="viewer-editor-toolbar">
            <span style={{ fontSize: '0.73rem', color: 'var(--text-muted)', fontWeight: 700 }}>快捷插入：</span>
            {MD_SNIPPETS.map((s) => (
              <button
                key={s.label}
                type="button"
                className="btn btn-secondary btn-xs"
                onClick={() => handleInsertSnippet(s)}
                title={s.title}
              >
                {s.label}
              </button>
            ))}
            <span style={{ marginLeft: 'auto', fontSize: '0.72rem', color: 'var(--text-dim)' }}>
              {editDraft.length.toLocaleString()} 字元
            </span>
          </div>
        )}

        {/* Modal Content Body */}
        <div
          ref={contentBodyRef}
          className="viewer-content-body"
          style={{
            padding: (isEditing || isHtml || (isPdf && !isElectron && cloudUrl)) ? 0 : undefined,
            overflow: isEditing ? 'hidden' : 'auto',
            display: isEditing ? 'flex' : 'block',
          }}
        >
          {loading && <ViewSkeleton variant="viewer" />}

          {!loading && desktopOnlyNotice && (
            <div style={{ padding: '3rem 1.5rem', textAlign: 'center', maxWidth: '460px', margin: '0 auto' }}>
              <CloudOff size={44} style={{ color: 'var(--text-dim)', marginBottom: '0.85rem' }} />
              <h3 style={{ margin: '0 0 0.5rem' }}>
                {isReferencePath(file.path) ? '此檔案為 Reference 本機原始大檔' : '檔案尚未上傳至雲端儲存庫'}
              </h3>
              <p style={{ color: 'var(--text-muted)', fontSize: '0.88rem', lineHeight: 1.6, margin: 0 }}>
                {isReferencePath(file.path)
                  ? '為節省雲端空間，Reference 資料夾內的大型原始課堂投影片與 PDF 僅保留在 Windows / Laptop 本機資料夾中。'
                  : '請在 Windows 或 Laptop 本機執行 `npm run sync:assets`（或於桌面版設定頁點「同步本機教材至雲端」），同步完成後即可於行動端直接閱讀。'}
              </p>
              <div style={{ marginTop: '1rem', fontSize: '0.76rem', color: 'var(--text-dim)' }}>
                <code>{file.path}</code>
              </div>
            </div>
          )}

          {!loading && !desktopOnlyNotice && error && (
            <div style={{ padding: '2rem', textAlign: 'center', color: 'var(--accent-danger)', width: '100%' }}>
              <h3>⚠️ 讀取失敗</h3>
              <p>{error}</p>
              {isElectron && (
                <button className="btn btn-primary" onClick={handleOpenExternal} style={{ marginTop: '1rem' }}>
                  <ExternalLink size={16} /> 直接用外部應用程式開啟
                </button>
              )}
            </div>
          )}

          {/* LIVE EDITOR MODE (Split / Edit / Preview) */}
          {!loading && !desktopOnlyNotice && !error && isEditing && (
            <div className={`viewer-split-editor mode-${editPaneMode}`}>
              {editPaneMode !== 'preview' && (
                <div className="viewer-editor-pane">
                  <textarea
                    ref={editorTextareaRef}
                    className="viewer-code-textarea"
                    value={editDraft}
                    onChange={(e) => setEditDraft(e.target.value)}
                    spellCheck={false}
                    placeholder="在此編輯 Markdown / HTML / 文字內容..."
                  />
                </div>
              )}

              {editPaneMode !== 'edit' && (
                <div className="viewer-preview-pane" style={{ padding: isHtml ? 0 : '1.4rem 1.75rem' }}>
                  {isHtml ? (
                    <iframe
                      title={`${file.title} 即時預覽`}
                      className="viewer-iframe"
                      style={{ borderRadius: 0 }}
                      srcDoc={activeTextForPreview}
                      sandbox="allow-scripts allow-same-origin"
                    />
                  ) : isMd ? (
                    <MarkdownMermaidView
                      ref={markdownContainerRef}
                      className="markdown-body"
                      onClick={handleContentClick}
                      html={renderedMarkdown}
                      idPrefix="viewer-edit-mermaid"
                    />
                  ) : (
                    <pre style={{ whiteSpace: 'pre-wrap', wordBreak: 'break-all', fontFamily: 'inherit', margin: 0 }}>
                      {activeTextForPreview}
                    </pre>
                  )}
                </div>
              )}
            </div>
          )}

          {/* STANDARD READ-ONLY PREVIEW MODE */}
          {!loading && !desktopOnlyNotice && !error && !isEditing && (
            <>
              {isHtml ? (
                <iframe
                  key={`${normalizedHtmlKey || filePath}-${htmlBridgeSeed.revision}`}
                  ref={htmlIframeRef}
                  title={file.title}
                  className="viewer-iframe"
                  srcDoc={bridgedHtmlSrcDoc}
                  onLoad={handleHtmlIframeLoad}
                  sandbox="allow-scripts allow-same-origin"
                />
              ) : isMd ? (
                <MarkdownMermaidView
                  ref={markdownContainerRef}
                  className="markdown-body"
                  onClick={handleContentClick}
                  html={renderedMarkdown}
                  idPrefix="viewer-mermaid"
                />
              ) : isImage ? (
                <div style={{ display: 'flex', flexDirection: 'column', alignItems: 'center', gap: '1rem' }}>
                  {cloudUrl ? (
                    <img
                      src={cloudUrl}
                      alt={file.title}
                      style={{ maxWidth: '100%', height: 'auto', borderRadius: '10px', boxShadow: 'var(--shadow-md)' }}
                    />
                  ) : (
                    <div style={{ textAlign: 'center', padding: '2rem' }}>
                      <ImageIcon size={44} style={{ color: 'var(--accent-blue)', marginBottom: '0.75rem' }} />
                      <p style={{ color: 'var(--text-muted)' }}>本機圖片檔案，點擊外部檢視：</p>
                      <button className="btn btn-primary" onClick={handleOpenExternal}>
                        <ExternalLink size={15} /> 開啟圖片
                      </button>
                    </div>
                  )}
                </div>
              ) : isPdf ? (
                !isElectron && cloudUrl ? (
                  <div style={{ display: 'flex', flexDirection: 'column', height: '100%' }}>
                    <div style={{
                      padding: '8px 14px',
                      background: 'var(--bg-input)',
                      borderBottom: '1px solid var(--border-color)',
                      display: 'flex',
                      alignItems: 'center',
                      justifyContent: 'space-between',
                      gap: '10px',
                      flexWrap: 'wrap',
                      fontSize: '0.78rem',
                      color: 'var(--text-muted)',
                    }}>
                      <span>若在 iPhone / iPad Safari 無法順暢翻頁，建議點右側按鈕以系統原生檢視器開啟。</span>
                      <a
                        href={cloudUrl}
                        target="_blank"
                        rel="noopener noreferrer"
                        className="btn btn-primary btn-xs"
                        style={{ textDecoration: 'none' }}
                      >
                        <ExternalLink size={13} /> 以原生 PDF 檢視器開啟
                      </a>
                    </div>
                    <iframe
                      title={file.title}
                      src={cloudUrl}
                      className="viewer-iframe"
                      style={{ flex: 1, borderRadius: 0 }}
                    />
                  </div>
                ) : (
                  <div style={{ textAlign: 'center', padding: '3rem' }}>
                    <BookOpen size={48} style={{ color: 'var(--accent-blue)', marginBottom: '1rem' }} />
                    <h3>PDF 格式文件</h3>
                    <p style={{ color: 'var(--text-muted)' }}>點擊下方按鈕以系統預設 PDF 閱讀器開啟檢視：</p>
                    <button className="btn btn-primary" onClick={handleOpenExternal} style={{ marginTop: '1rem' }}>
                      <ExternalLink size={16} /> 開啟 PDF 閱讀
                    </button>
                  </div>
                )
              ) : (
                <pre style={{ whiteSpace: 'pre-wrap', wordBreak: 'break-all', fontFamily: 'inherit' }}>
                  {rawContent}
                </pre>
              )}
            </>
          )}
        </div>
      </div>

      <ConfirmDialog
        isOpen={Boolean(dirtyConfirmAction)}
        title={
          dirtyConfirmAction === 'close'
            ? '放棄未儲存的編輯並關閉？'
            : dirtyConfirmAction === 'exit-edit'
              ? '放棄未儲存的修改並退出編輯？'
              : '放棄未儲存的修改並切換文件？'
        }
        message="目前文件尚有未儲存的變更，繼續操作將會遺失這些修改。"
        confirmLabel="放棄變更"
        cancelLabel="繼續編輯"
        danger
        onCancel={() => setDirtyConfirmAction(null)}
        onConfirm={() => {
          const action = dirtyConfirmAction;
          setDirtyConfirmAction(null);
          if (action === 'close') {
            persistCurrentScrollPosition(true);
            onClose();
          } else if (action === 'exit-edit') {
            refreshHtmlBridgeSeed();
            setEditDraft(rawContent);
            setSaveError('');
            setIsEditing(false);
          } else if (action?.type === 'back') {
            persistCurrentScrollPosition(true);
            onNavigateBack?.();
          } else if (action?.type === 'navigate' && action?.targetFile) {
            persistCurrentScrollPosition(true);
            onNavigateFile?.(action.targetFile);
          }
        }}
      />
    </div>
  );
});

export default ArtifactViewerModal;
