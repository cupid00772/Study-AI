import { useState, useMemo, useRef, useEffect, useCallback } from 'react';
import {
  GitBranch,
  Shuffle,
  Search,
  ZoomIn,
  ZoomOut,
  Maximize2,
  ChevronRight,
  ChevronDown,
  BookOpen,
  Play,
  Eye,
  EyeOff,
  AlertTriangle,
  Sparkles,
  Clock,
  Layers,
  CheckCircle2,
  RefreshCw,
  ChevronsDown,
  ChevronsUp,
  X,
} from 'lucide-react';
import { renderMarkdownWithKatex } from '../utils/markdownRenderer';
import {
  buildSubjectMindmapTree,
  computeMindmapLayout,
  buildCustomDrillExam,
} from '../utils/questionBankTreeUtils';

const SUBJECT_ORDER = ['微積分', '計算機概論', '英文'];

function KatexText({ content, className = '' }) {
  const html = useMemo(() => renderMarkdownWithKatex(content || ''), [content]);
  return (
    <div
      className={`arena-markdown markdown-body qb-katex-inline ${className}`}
      dangerouslySetInnerHTML={{ __html: html }}
    />
  );
}

export default function QuestionBankMindmap({
  questionBanks = {},
  isLoadingBanks = false,
  decayRows = [],
  mistakeBank = [],
  history = [],
  initialSubject = '微積分',
  onStartCustomDrill,
  onReloadBanks,
  showToast,
}) {
  const availableSubjects = useMemo(() => {
    const ordered = SUBJECT_ORDER.filter((s) => questionBanks[s]);
    return ordered.length > 0 ? ordered : SUBJECT_ORDER;
  }, [questionBanks]);

  const [selectedSubject, setSelectedSubject] = useState(() =>
    questionBanks[initialSubject] ? initialSubject : availableSubjects[0] || '微積分'
  );
  const activeSubject = questionBanks[selectedSubject]
    ? selectedSubject
    : availableSubjects[0] || '微積分';

  const activeBank = questionBanks[activeSubject] || null;

  const tree = useMemo(
    () => buildSubjectMindmapTree(activeBank, decayRows),
    [activeBank, decayRows]
  );

  // Expand top chapters initially per subject so the 3-level curved tree looks rich immediately
  const [expandedBySubject, setExpandedBySubject] = useState({});
  const expandedChapterIds = useMemo(() => {
    const stored = expandedBySubject[activeSubject];
    if (stored) return new Set(stored);
    if (!tree) return new Set();
    return new Set(tree.chapters.slice(0, 2).map((c) => c.id));
  }, [expandedBySubject, activeSubject, tree]);

  const [selectedNodeId, setSelectedNodeId] = useState(null);
  const [hoveredInfo, setHoveredInfo] = useState(null);
  const [searchQuery, setSearchQuery] = useState('');

  // Drawer controls
  const [drawerTab, setDrawerTab] = useState('drill'); // 'drill' | 'browse'
  const [drawerOpen, setDrawerOpen] = useState(true);
  const [drillCount, setDrillCount] = useState(10);
  const [difficultyFilter, setDifficultyFilter] = useState('all'); // 'all' | 'hard_trap' | 'trap_only'
  const [timedMode, setTimedMode] = useState(true);
  const [prioritizeMistakes, setPrioritizeMistakes] = useState(true);

  // Browse list controls
  const [browseFilter, setBrowseFilter] = useState('');
  const [browseDiffFilter, setBrowseDiffFilter] = useState('all');
  const [visibleLimit, setVisibleLimit] = useState(30);
  const [revealedIds, setRevealedIds] = useState(() => new Set());

  // Canvas Pan & Zoom
  const viewportRef = useRef(null);
  const lastFittedKeyRef = useRef('');
  const [zoom, setZoom] = useState(0.92);
  const [pan, setPan] = useState({ x: 24, y: 20 });
  const dragRef = useRef({ active: false, startX: 0, startY: 0, origX: 0, origY: 0 });

  const layout = useMemo(
    () => computeMindmapLayout(tree, expandedChapterIds, searchQuery),
    [tree, expandedChapterIds, searchQuery]
  );

  // Fit tree inside viewport cleanly
  const fitMindmapToView = useCallback(() => {
    const el = viewportRef.current;
    if (!el || !layout.width || !layout.height) return false;
    el.scrollTop = 0;
    el.scrollLeft = 0;
    const rect = el.getBoundingClientRect();
    if (rect.width < 100 || rect.height < 100) return false;
    const scaleX = (rect.width - 36) / layout.width;
    const scaleY = (rect.height - 54) / layout.height;
    const targetZoom = Math.max(0.24, Math.min(1.05, Math.min(scaleX, scaleY)));
    const offsetX = Math.max(14, (rect.width - layout.width * targetZoom) / 2);
    const offsetY = Math.max(14, (rect.height - 28 - layout.height * targetZoom) / 2);
    setZoom(Number(targetZoom.toFixed(2)));
    setPan({ x: Math.round(offsetX), y: Math.round(offsetY) });
    return true;
  }, [layout.width, layout.height]);

  useEffect(() => {
    if (!tree) return undefined;
    const fitKey = `${activeSubject}::${tree.totalProblems}`;
    if (lastFittedKeyRef.current === fitKey) return undefined;
    const rafId = requestAnimationFrame(() => {
      if (fitMindmapToView()) {
        lastFittedKeyRef.current = fitKey;
      }
    });
    return () => cancelAnimationFrame(rafId);
  }, [activeSubject, tree, fitMindmapToView]);

  const handleSwitchSubject = useCallback((subj) => {
    setSelectedSubject(subj);
    setSelectedNodeId(null);
    setBrowseFilter('');
    setVisibleLimit(30);
    setRevealedIds(new Set());
  }, []);

  // Resolve currently selected node from tree
  const selectedNode = useMemo(() => {
    if (!tree) return null;
    if (!selectedNodeId || selectedNodeId === tree.id) return tree;
    for (const c of tree.chapters) {
      if (c.id === selectedNodeId) return c;
      for (const t of c.types) {
        if (t.id === selectedNodeId) return t;
      }
    }
    return tree;
  }, [tree, selectedNodeId]);

  const setExpandedSet = useCallback(
    (nextSet) => {
      setExpandedBySubject((prev) => ({
        ...prev,
        [activeSubject]: Array.from(nextSet),
      }));
    },
    [activeSubject]
  );

  const toggleChapterExpand = useCallback(
    (chapId, forceExpand = null) => {
      const next = new Set(expandedChapterIds);
      const shouldOpen = forceExpand !== null ? forceExpand : !next.has(chapId);
      if (shouldOpen) next.add(chapId);
      else next.delete(chapId);
      setExpandedSet(next);
    },
    [expandedChapterIds, setExpandedSet]
  );

  const expandAllChapters = useCallback(() => {
    if (!tree) return;
    setExpandedSet(new Set(tree.chapters.map((c) => c.id)));
  }, [tree, setExpandedSet]);

  const collapseAllChapters = useCallback(() => {
    setExpandedSet(new Set());
  }, [setExpandedSet]);

  const handleSelectNode = useCallback(
    (node) => {
      setSelectedNodeId(node.id);
      setDrawerOpen(true);
      setVisibleLimit(30);
      if (node.kind === 'chapter' && !expandedChapterIds.has(node.id)) {
        toggleChapterExpand(node.id, true);
      }
    },
    [expandedChapterIds, toggleChapterExpand]
  );

  // Filtered pool for Drill tab
  const filteredDrillPool = useMemo(() => {
    const base = selectedNode?.problems || [];
    if (difficultyFilter === 'hard_trap') {
      const f = base.filter((p) => p.difficulty === 'Hard' || p.difficulty === 'NTHU-CS Trap');
      return f;
    }
    if (difficultyFilter === 'trap_only') {
      const f = base.filter((p) => p.difficulty === 'NTHU-CS Trap' || Boolean(p.pitfallRaw));
      return f;
    }
    return base;
  }, [selectedNode, difficultyFilter]);

  const effectiveMaxDrill = Math.max(1, filteredDrillPool.length);
  const clampedDrillCount = Math.max(1, Math.min(drillCount, effectiveMaxDrill));

  const launchDrill = useCallback(
    (overrideProbs = null, overrideTitle = null, overrideCount = null) => {
      if (!tree) return;
      const pool = overrideProbs || selectedNode?.problems || [];
      if (pool.length === 0) {
        if (showToast) showToast('此分類目前無符合條件的題目');
        return;
      }
      const nodeTitle =
        overrideTitle ||
        (selectedNode?.kind === 'subject'
          ? '全科綜合'
          : selectedNode?.kind === 'chapter'
            ? selectedNode.shortLabel
            : selectedNode?.label || '自選題組');
      const countToDraw =
        overrideCount || (overrideProbs ? Math.min(5, pool.length) : clampedDrillCount);
      const diff = overrideProbs ? 'all' : difficultyFilter;

      const customExam = buildCustomDrillExam({
        subject: tree.subject,
        nodeTitle,
        problems: pool,
        passages: tree.passages,
        count: countToDraw,
        difficultyFilter: diff,
        prioritizeMistakes,
        timedMode,
        mistakeBank,
        history,
      });
      if (typeof onStartCustomDrill === 'function') {
        onStartCustomDrill(customExam);
      }
    },
    [
      tree,
      selectedNode,
      clampedDrillCount,
      difficultyFilter,
      prioritizeMistakes,
      timedMode,
      mistakeBank,
      history,
      onStartCustomDrill,
      showToast,
    ]
  );

  // Filtered list for Browse tab
  const filteredBrowseProblems = useMemo(() => {
    const list = selectedNode?.problems || [];
    const q = browseFilter.trim().toLowerCase();
    return list.filter((p) => {
      if (browseDiffFilter === 'hard_trap' && p.difficulty !== 'Hard' && p.difficulty !== 'NTHU-CS Trap') {
        return false;
      }
      if (browseDiffFilter === 'trap_only' && p.difficulty !== 'NTHU-CS Trap' && !p.pitfallRaw) {
        return false;
      }
      if (!q) return true;
      return (
        p.promptRaw.toLowerCase().includes(q) ||
        p.questionType.toLowerCase().includes(q) ||
        p.id.toLowerCase().includes(q) ||
        p.sourcePdf.toLowerCase().includes(q)
      );
    });
  }, [selectedNode, browseFilter, browseDiffFilter]);

  const toggleRevealProblem = useCallback((probId) => {
    setRevealedIds((prev) => {
      const next = new Set(prev);
      if (next.has(probId)) next.delete(probId);
      else next.add(probId);
      return next;
    });
  }, []);

  // Mouse pan & Ctrl-wheel zoom handlers
  const handleMouseDown = (e) => {
    if (e.target.closest('button') || e.target.closest('input') || e.target.closest('.qb-node-card')) {
      return;
    }
    dragRef.current = {
      active: true,
      startX: e.clientX,
      startY: e.clientY,
      origX: pan.x,
      origY: pan.y,
    };
  };

  const handleMouseMove = (e) => {
    if (!dragRef.current.active) return;
    setPan({
      x: dragRef.current.origX + (e.clientX - dragRef.current.startX),
      y: dragRef.current.origY + (e.clientY - dragRef.current.startY),
    });
  };

  const handleMouseUp = () => {
    dragRef.current.active = false;
  };

  const handleWheel = (e) => {
    if (e.ctrlKey || e.metaKey) {
      e.preventDefault();
      const delta = e.deltaY < 0 ? 0.08 : -0.08;
      setZoom((z) => Number(Math.max(0.24, Math.min(1.5, z + delta)).toFixed(2)));
    } else {
      setPan((prev) => ({
        x: prev.x - (e.shiftKey ? e.deltaY : e.deltaX) * 0.5,
        y: prev.y - (e.shiftKey ? 0 : e.deltaY) * 0.5,
      }));
    }
  };

  if (isLoadingBanks && !tree) {
    return (
      <div className="arena-empty-card">
        <RefreshCw size={26} className="spin" />
        <h3>正在載入三科題庫知識樹...</h3>
        <p>正在解析微積分、計算機概論與英文完整題庫 JSON。</p>
      </div>
    );
  }

  if (!tree) {
    return (
      <div className="arena-empty-card">
        <GitBranch size={28} />
        <h3>尚未載入題庫知識樹資料</h3>
        <p>請點擊下方按鈕重新掃描工作區 `Test_Bank/Question_Bank/` 題庫 JSON。</p>
        <button type="button" className="arena-btn-primary" onClick={onReloadBanks}>
          <RefreshCw size={14} /> 重新載入題庫
        </button>
      </div>
    );
  }

  return (
    <div className="qb-mindmap-shell">
      {/* Top Subject Bar + Canvas Toolbar */}
      <div className="qb-mindmap-topbar">
        <div className="qb-subject-switcher">
          {SUBJECT_ORDER.map((subj) => {
            const b = questionBanks[subj];
            const isActive = activeSubject === subj;
            const totalP = b?.problems?.length || 0;
            const totalC = b ? Object.keys(b.chapterCounts || {}).length : 0;
            return (
              <button
                key={subj}
                type="button"
                className={`qb-subj-tab ${isActive ? 'active' : ''}`}
                disabled={!b}
                onClick={() => handleSwitchSubject(subj)}
              >
                <span className={`qb-subj-dot is-${subj === '微積分' ? 'calc' : subj === '計算機概論' ? 'cs' : 'eng'}`} />
                <span className="qb-subj-name">{subj}</span>
                <span className="qb-subj-badge">
                  {b ? `${totalP} 題 · ${totalC} 章` : '未載入'}
                </span>
              </button>
            );
          })}
        </div>

        <div className="qb-toolbar-controls">
          <div className="qb-search-wrap">
            <Search size={14} />
            <input
              type="text"
              value={searchQuery}
              onChange={(e) => setSearchQuery(e.target.value)}
              placeholder="搜尋章節、題型或關鍵字..."
              aria-label="搜尋題庫章節或題型"
            />
            {searchQuery && (
              <button
                type="button"
                className="qb-search-clear"
                onClick={() => setSearchQuery('')}
                title="清除搜尋"
              >
                <X size={13} />
              </button>
            )}
          </div>

          <div className="qb-btn-group">
            <button
              type="button"
              className="qb-tool-btn"
              onClick={expandAllChapters}
              title="展開全部章節題型"
            >
              <ChevronsDown size={14} /> 全部展開
            </button>
            <button
              type="button"
              className="qb-tool-btn"
              onClick={collapseAllChapters}
              title="收合至章節層"
            >
              <ChevronsUp size={14} /> 收合
            </button>
          </div>

          <div className="qb-btn-group">
            <button
              type="button"
              className="qb-tool-btn"
              onClick={() => setZoom((z) => Number(Math.max(0.24, z - 0.1).toFixed(2)))}
              title="縮小"
            >
              <ZoomOut size={14} />
            </button>
            <span className="qb-zoom-label">{Math.round(zoom * 100)}%</span>
            <button
              type="button"
              className="qb-tool-btn"
              onClick={() => setZoom((z) => Number(Math.min(1.5, z + 0.1).toFixed(2)))}
              title="放大"
            >
              <ZoomIn size={14} />
            </button>
            <button
              type="button"
              className="qb-tool-btn"
              onClick={fitMindmapToView}
              title="自動縮放至合適大小"
            >
              <Maximize2 size={14} /> 置中
            </button>
          </div>

          <button
            type="button"
            className="arena-btn-primary qb-quick-draw-btn"
            onClick={() => {
              setDrawerTab('drill');
              setDrawerOpen(true);
              launchDrill();
            }}
            title={`從目前選取節點隨機抽出 ${clampedDrillCount} 題開始作答`}
          >
            <Shuffle size={14} /> 快速抽題作答
          </button>
        </div>
      </div>

      {/* Main Split Workspace: Interactive Curved Mindmap + Action Drawer */}
      <div className={`qb-mindmap-workspace ${drawerOpen ? 'has-drawer' : ''}`}>
        <div
          ref={viewportRef}
          className="qb-canvas-viewport"
          onMouseDown={handleMouseDown}
          onMouseMove={handleMouseMove}
          onMouseUp={handleMouseUp}
          onMouseLeave={handleMouseUp}
          onWheel={handleWheel}
          onScroll={(e) => {
            if (e.currentTarget.scrollTop !== 0 || e.currentTarget.scrollLeft !== 0) {
              e.currentTarget.scrollTop = 0;
              e.currentTarget.scrollLeft = 0;
            }
          }}
        >
          {/* Floating Help Hint */}
          <div className="qb-canvas-hint">
            <span>拖曳畫布平移 · Ctrl+滾輪縮放 · 點擊任一節點查看題型與抽題</span>
            {!drawerOpen && (
              <button
                type="button"
                className="qb-reopen-drawer-btn"
                onClick={() => setDrawerOpen(true)}
              >
                開啟側邊操作面板
              </button>
            )}
          </div>

          <div
            className="qb-canvas-stage"
            style={{
              width: `${layout.width}px`,
              height: `${layout.height}px`,
              transform: `translate(${pan.x}px, ${pan.y}px) scale(${zoom})`,
              transformOrigin: '0 0',
            }}
          >
            {/* Curved Bezier Connectors Layer */}
            <svg
              className="qb-edges-svg"
              width={layout.width}
              height={layout.height}
              viewBox={`0 0 ${layout.width} ${layout.height}`}
            >
              {layout.edges.map((edge) => {
                const isHighlighted =
                  hoveredInfo?.id === edge.toId ||
                  hoveredInfo?.chapterId === edge.toId ||
                  (selectedNodeId && (selectedNodeId === edge.toId || selectedNodeId === edge.fromId));
                return (
                  <path
                    key={edge.id}
                    d={edge.d}
                    fill="none"
                    stroke={edge.color}
                    strokeWidth={isHighlighted ? edge.strokeWidth + 1.4 : edge.strokeWidth}
                    strokeOpacity={edge.dimmed ? 0.16 : isHighlighted ? 0.96 : 0.62}
                    strokeLinecap="round"
                    className="qb-edge-path"
                  />
                );
              })}
            </svg>

            {/* Interactive Mindmap Nodes */}
            {layout.nodes.map((node) => {
              const isSelected = selectedNodeId === node.id;

              if (node.kind === 'subject') {
                return (
                  <div
                    key={node.id}
                    role="button"
                    tabIndex={0}
                    className={`qb-node-card is-root ${isSelected ? 'is-selected' : ''}`}
                    style={{
                      left: `${node.x}px`,
                      top: `${node.y}px`,
                      width: `${node.width}px`,
                      minHeight: `${node.height}px`,
                      '--node-accent': node.color,
                    }}
                    onClick={() => handleSelectNode(node)}
                    onKeyDown={(e) => e.key === 'Enter' && handleSelectNode(node)}
                    onMouseEnter={() => setHoveredInfo({ id: node.id })}
                    onMouseLeave={() => setHoveredInfo(null)}
                  >
                    <div className="qb-root-title">
                      <GitBranch size={17} />
                      <span>{node.label} 題庫</span>
                    </div>
                    <div className="qb-root-meta">
                      <strong>{node.totalProblems}</strong> 題 · {node.totalChapters} 章 · {node.totalTypes} 題型
                    </div>
                    {node.totalErrata > 0 && (
                      <div className="qb-root-errata">
                        含 {node.totalErrata} 處筆記勘誤警報
                      </div>
                    )}
                  </div>
                );
              }

              if (node.kind === 'chapter') {
                return (
                  <div
                    key={node.id}
                    role="button"
                    tabIndex={0}
                    className={`qb-node-card is-chapter ${isSelected ? 'is-selected' : ''} ${node.isMatch ? 'is-match' : ''} ${node.isDimmed ? 'is-dimmed' : ''}`}
                    style={{
                      left: `${node.x}px`,
                      top: `${node.y}px`,
                      width: `${node.width}px`,
                      minHeight: `${node.height}px`,
                      '--node-accent': node.accentColor,
                    }}
                    onClick={() => handleSelectNode(node)}
                    onKeyDown={(e) => e.key === 'Enter' && handleSelectNode(node)}
                    onMouseEnter={() => setHoveredInfo({ id: node.id, chapterId: node.id })}
                    onMouseLeave={() => setHoveredInfo(null)}
                  >
                    <div className="qb-chap-main">
                      <span className="qb-status-dot" title={`掌握度狀態：${node.status}`}>
                        {node.status}
                      </span>
                      <span className="qb-chap-title" title={node.label}>
                        {node.shortLabel}
                      </span>
                    </div>
                    <div className="qb-chap-right">
                      <span className="qb-count-pill">
                        {node.problemCount} 題 / {node.typeCount} 型
                      </span>
                      <button
                        type="button"
                        className="qb-expand-toggle"
                        aria-label={node.isExpanded ? '收合題型' : '展開題型'}
                        onClick={(e) => {
                          e.stopPropagation();
                          toggleChapterExpand(node.id);
                        }}
                      >
                        {node.isExpanded ? <ChevronDown size={15} /> : <ChevronRight size={15} />}
                      </button>
                    </div>
                  </div>
                );
              }

              // Question Type Leaf Node
              return (
                <div
                  key={node.id}
                  role="button"
                  tabIndex={0}
                  className={`qb-node-card is-type ${isSelected ? 'is-selected' : ''} ${node.isMatch ? 'is-match' : ''} ${node.isDimmed ? 'is-dimmed' : ''}`}
                  style={{
                    left: `${node.x}px`,
                    top: `${node.y}px`,
                    width: `${node.width}px`,
                    minHeight: `${node.height}px`,
                    '--node-accent': node.accentColor,
                  }}
                  onClick={() => handleSelectNode(node)}
                  onKeyDown={(e) => e.key === 'Enter' && handleSelectNode(node)}
                  onMouseEnter={() => setHoveredInfo({ id: node.id })}
                  onMouseLeave={() => setHoveredInfo(null)}
                >
                  <span className="qb-type-dot" />
                  <span className="qb-type-title" title={node.label}>
                    {node.label}
                  </span>
                  <div className="qb-type-badges">
                    {node.trapCount > 0 && (
                      <span className="qb-trap-mini" title={`含 ${node.trapCount} 題高危/筆記易錯陷阱`}>
                        ⚠️
                      </span>
                    )}
                    <span className="qb-count-pill is-leaf">{node.problemCount} 題</span>
                  </div>
                </div>
              );
            })}
          </div>
        </div>

        {/* Right Side Inspection & Random Quiz Drawer */}
        {drawerOpen && selectedNode && (
          <aside className="qb-drawer">
            <div className="qb-drawer-head">
              <div>
                <div className="qb-drawer-breadcrumb">
                  <span>{tree.subject}</span>
                  {selectedNode.kind === 'chapter' && (
                    <>
                      <span>›</span>
                      <span>章節</span>
                    </>
                  )}
                  {selectedNode.kind === 'type' && (
                    <>
                      <span>›</span>
                      <span>{selectedNode.chapterLabel.replace(/\s*\([^)]*\)$/, '')}</span>
                      <span>›</span>
                      <span>題型</span>
                    </>
                  )}
                </div>
                <h3 className="qb-drawer-title">
                  {selectedNode.kind === 'subject'
                    ? `${tree.label} 完整題庫`
                    : selectedNode.kind === 'chapter'
                      ? selectedNode.shortLabel
                      : selectedNode.label}
                </h3>
              </div>
              <button
                type="button"
                className="qb-drawer-close"
                onClick={() => setDrawerOpen(false)}
                title="收合側邊面板"
              >
                <X size={16} />
              </button>
            </div>

            <div className="qb-drawer-stats">
              <div className="qb-stat-chip">
                <span>題目數</span>
                <strong>{selectedNode.problems?.length || 0}</strong>
              </div>
              <div className="qb-stat-chip">
                <span>Hard / Trap</span>
                <strong>
                  {selectedNode.hardTrapCount ?? 0}
                </strong>
              </div>
              <div className="qb-stat-chip">
                <span>題型分類</span>
                <strong>
                  {selectedNode.kind === 'type'
                    ? 1
                    : selectedNode.kind === 'chapter'
                      ? selectedNode.typeCount
                      : tree.totalTypes}
                </strong>
              </div>
            </div>

            <div className="qb-drawer-tabs">
              <button
                type="button"
                className={`qb-drawer-tab ${drawerTab === 'drill' ? 'active' : ''}`}
                onClick={() => setDrawerTab('drill')}
              >
                <Shuffle size={14} /> 隨機抽題作答
              </button>
              <button
                type="button"
                className={`qb-drawer-tab ${drawerTab === 'browse' ? 'active' : ''}`}
                onClick={() => setDrawerTab('browse')}
              >
                <BookOpen size={14} /> 檢視所有題型與題目
              </button>
            </div>

            <div className="qb-drawer-body">
              {drawerTab === 'drill' ? (
                <div className="qb-drill-panel">
                  <div className="qb-field-group">
                    <label>1. 選擇抽選題數（可用題池：{filteredDrillPool.length} 題）</label>
                    <div className="qb-preset-pills">
                      {[5, 10, 15, 20].map((n) => (
                        <button
                          key={n}
                          type="button"
                          disabled={filteredDrillPool.length === 0}
                          className={`qb-preset-btn ${clampedDrillCount === Math.min(n, effectiveMaxDrill) && drillCount === n ? 'active' : ''}`}
                          onClick={() => setDrillCount(n)}
                        >
                          {n} 題
                        </button>
                      ))}
                      <button
                        type="button"
                        disabled={filteredDrillPool.length === 0}
                        className={`qb-preset-btn ${drillCount >= effectiveMaxDrill ? 'active' : ''}`}
                        onClick={() => setDrillCount(effectiveMaxDrill)}
                      >
                        全部 ({effectiveMaxDrill})
                      </button>
                    </div>

                    <div className="qb-custom-count-row">
                      <label htmlFor="qb-custom-drill-count">自訂題數：</label>
                      <input
                        id="qb-custom-drill-count"
                        type="number"
                        min={1}
                        max={effectiveMaxDrill}
                        value={clampedDrillCount}
                        onChange={(e) =>
                          setDrillCount(Math.max(1, Number(e.target.value || 1)))
                        }
                      />
                      <span className="qb-hint-muted">題（最多 {effectiveMaxDrill} 題）</span>
                    </div>
                  </div>

                  <div className="qb-field-group">
                    <label>2. 難度與陷阱篩選</label>
                    <div className="qb-diff-pills">
                      {[
                        { id: 'all', label: '全部隨機' },
                        { id: 'hard_trap', label: 'Hard + Trap 進階' },
                        { id: 'trap_only', label: '專攻高危陷阱 ⚠️' },
                      ].map((opt) => (
                        <button
                          key={opt.id}
                          type="button"
                          className={`qb-diff-btn ${difficultyFilter === opt.id ? 'active' : ''}`}
                          onClick={() => setDifficultyFilter(opt.id)}
                        >
                          {opt.label}
                        </button>
                      ))}
                    </div>
                  </div>

                  <div className="qb-field-group">
                    <label>3. 作答模式設定</label>
                    <label className="qb-toggle-row">
                      <input
                        type="checkbox"
                        checked={timedMode}
                        onChange={(e) => setTimedMode(e.target.checked)}
                      />
                      <span>
                        <Clock size={14} /> 啟用倒數計時（預估{' '}
                        {Math.min(
                          100,
                          Math.max(
                            5,
                            clampedDrillCount * (tree.subject === '微積分' ? 6 : 3)
                          )
                        )}{' '}
                        分鐘）
                      </span>
                    </label>
                    <label className="qb-toggle-row">
                      <input
                        type="checkbox"
                        checked={prioritizeMistakes}
                        onChange={(e) => setPrioritizeMistakes(e.target.checked)}
                      />
                      <span>
                        <Sparkles size={14} /> 優先納入既有未解決錯題
                      </span>
                    </label>
                  </div>

                  <div className="qb-drill-preview-box">
                    <CheckCircle2 size={15} />
                    <span>
                      將從「<strong>{selectedNode.kind === 'subject' ? tree.subject : selectedNode.shortLabel || selectedNode.label}</strong>」隨機抽出{' '}
                      <strong>{filteredDrillPool.length > 0 ? clampedDrillCount : 0} 題</strong>，直接進入 Task Commander 計時作答、對照詳解並同步錯題本。
                    </span>
                  </div>

                  <button
                    type="button"
                    className="arena-btn-primary qb-start-drill-cta"
                    disabled={filteredDrillPool.length === 0}
                    onClick={() => launchDrill()}
                  >
                    <Play size={16} /> 開始作答 ({filteredDrillPool.length > 0 ? clampedDrillCount : 0} 題)
                  </button>

                  {/* Sub-types quick jump when on Subject or Chapter */}
                  {(selectedNode.kind === 'chapter' || selectedNode.kind === 'subject') && (
                    <div className="qb-subtypes-mini-list">
                      <div className="qb-mini-header">
                        <Layers size={13} /> 包含題型一覽（點一下即可切換或快抽）
                      </div>
                      {(selectedNode.kind === 'chapter'
                        ? selectedNode.types
                        : tree.chapters
                      ).map((child) => (
                        <div key={child.id} className="qb-mini-row">
                          <button
                            type="button"
                            className="qb-mini-link"
                            onClick={() => handleSelectNode(child)}
                          >
                            <span>{child.shortLabel || child.label}</span>
                            <span className="qb-mini-cnt">{child.problemCount} 題</span>
                          </button>
                          <button
                            type="button"
                            className="qb-mini-zap"
                            title={`從「${child.shortLabel || child.label}」快抽 ${Math.min(5, child.problemCount)} 題`}
                            onClick={() =>
                              launchDrill(
                                child.problems,
                                child.shortLabel || child.label,
                                Math.min(5, child.problemCount)
                              )
                            }
                          >
                            快抽 {Math.min(5, child.problemCount)}
                          </button>
                        </div>
                      ))}
                    </div>
                  )}
                </div>
              ) : (
                <div className="qb-browse-panel">
                  {/* Show sub-type grid cards when browsing Subject or Chapter */}
                  {selectedNode.kind === 'chapter' && (
                    <div className="qb-type-cards-grid">
                      {selectedNode.types.map((tp) => (
                        <div key={tp.id} className="qb-type-card">
                          <div className="qb-type-card-top">
                            <strong>{tp.label}</strong>
                            <span className="qb-count-pill">{tp.problemCount} 題</span>
                          </div>
                          <div className="qb-type-card-actions">
                            <button
                              type="button"
                              className="qb-tool-btn"
                              onClick={() => handleSelectNode(tp)}
                            >
                              只看此題型
                            </button>
                            <button
                              type="button"
                              className="qb-tool-btn is-accent"
                              onClick={() =>
                                launchDrill(
                                  tp.problems,
                                  tp.label,
                                  Math.min(5, tp.problemCount)
                                )
                              }
                            >
                              <Shuffle size={12} /> 快抽 {Math.min(5, tp.problemCount)} 題
                            </button>
                          </div>
                        </div>
                      ))}
                    </div>
                  )}

                  <div className="qb-browse-filters">
                    <div className="qb-search-wrap is-full">
                      <Search size={13} />
                      <input
                        type="text"
                        value={browseFilter}
                        onChange={(e) => setBrowseFilter(e.target.value)}
                        placeholder="篩選題目內容、編號或來源..."
                        aria-label="篩選題目內容、編號或來源"
                      />
                    </div>
                    <select
                      value={browseDiffFilter}
                      onChange={(e) => setBrowseDiffFilter(e.target.value)}
                      className="qb-select-diff"
                      aria-label="篩選難度"
                    >
                      <option value="all">全部難度 ({selectedNode.problems?.length || 0})</option>
                      <option value="hard_trap">僅看 Hard + Trap</option>
                      <option value="trap_only">僅看高危陷阱 ⚠️</option>
                    </select>
                  </div>

                  <div className="qb-problem-list">
                    {filteredBrowseProblems.slice(0, visibleLimit).map((prob) => {
                      const isRevealed = revealedIds.has(prob.id);
                      const parsedOpt =
                        prob.rawOptions.length > 0
                          ? prob.rawOptions
                          : [];
                      return (
                        <article key={prob.id} className="qb-problem-item">
                          <div className="qb-problem-meta">
                            <span className="qb-prob-id">{prob.id}</span>
                            <span className="qb-prob-type">{prob.questionType}</span>
                            {prob.difficulty && (
                              <span
                                className={`qb-prob-diff ${prob.difficulty.includes('Trap') ? 'is-trap' : prob.difficulty === 'Hard' ? 'is-hard' : ''}`}
                              >
                                {prob.difficulty}
                              </span>
                            )}
                          </div>

                          <KatexText content={prob.promptFormatted} className="qb-prob-prompt" />

                          {parsedOpt.length > 0 && (
                            <div className="qb-prob-opts">
                              {parsedOpt.map((optStr, i) => (
                                <div key={i} className="qb-prob-opt-line">
                                  <KatexText content={String(optStr)} />
                                </div>
                              ))}
                            </div>
                          )}

                          <div className="qb-problem-footer">
                            <span className="qb-prob-src">
                              {prob.sourcePdf}
                              {prob.page ? ` p.${prob.page}` : ''}
                            </span>
                            <div className="qb-problem-actions">
                              <button
                                type="button"
                                className="qb-tool-btn"
                                onClick={() => toggleRevealProblem(prob.id)}
                              >
                                {isRevealed ? <EyeOff size={13} /> : <Eye size={13} />}
                                {isRevealed ? '隱藏答案' : '看答案與解析'}
                              </button>
                              <button
                                type="button"
                                className="qb-tool-btn is-accent"
                                onClick={() =>
                                  launchDrill([prob], `${prob.id} 單題練習`, 1)
                                }
                              >
                                <Play size={12} /> 單題作答
                              </button>
                            </div>
                          </div>

                          {isRevealed && (
                            <div className="qb-prob-reveal">
                              <div className="qb-reveal-row">
                                <strong>標準答案：</strong>
                                <KatexText content={prob.answerFormatted} />
                              </div>
                              {prob.coreMethodFormatted && (
                                <div className="qb-reveal-row">
                                  <strong>核心思路：</strong>
                                  <KatexText content={prob.coreMethodFormatted} />
                                </div>
                              )}
                              {prob.explanationFormatted && (
                                <div className="qb-reveal-row">
                                  <strong>完整詳解：</strong>
                                  <KatexText content={prob.explanationFormatted} />
                                </div>
                              )}
                              {prob.pitfallFormatted && (
                                <div className="qb-reveal-row is-pitfall">
                                  <strong>
                                    <AlertTriangle size={13} /> 陷阱警報：
                                  </strong>
                                  <KatexText content={prob.pitfallFormatted} />
                                </div>
                              )}
                            </div>
                          )}
                        </article>
                      );
                    })}

                    {filteredBrowseProblems.length > visibleLimit && (
                      <button
                        type="button"
                        className="arena-btn-secondary qb-load-more-btn"
                        onClick={() => setVisibleLimit((v) => v + 30)}
                      >
                        載入更多題目（尚餘 {filteredBrowseProblems.length - visibleLimit} 題）
                      </button>
                    )}

                    {filteredBrowseProblems.length === 0 && (
                      <div className="qb-empty-browse">找不到符合篩選條件的題目。</div>
                    )}
                  </div>
                </div>
              )}
            </div>
          </aside>
        )}
      </div>
    </div>
  );
}

