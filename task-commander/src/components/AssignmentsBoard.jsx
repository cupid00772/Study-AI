import { useState, useMemo } from 'react';
import { createPortal } from 'react-dom';
import SlidingContainer from './SlidingContainer';
import ConfirmDialog from './ConfirmDialog';
import { useModalA11y } from '../hooks/useModalA11y';
import {
  CheckCircle2,
  Clock,
  AlertTriangle,
  FileText,
  Sparkles,
  Trash2,
  ExternalLink,
  Plus,
  X,
  Play,
  RotateCcw,
  Search,
} from 'lucide-react';
import { diffDaysFromToday, isNoiseAssignment, openExternalUrl } from '../utils/academicUtils';

export default function AssignmentsBoard({
  assignments = [],
  courses = [],
  onChangeStatus,
  onDeleteAssignment,
  onDeleteAllAssignments,
  onAddAssignment,
  onPreviewFile,
  isMobile = false,
}) {
  const [selectedCourse, setSelectedCourse] = useState('ALL');
  const [searchQuery, setSearchQuery] = useState('');
  const [viewMode, setViewMode] = useState(() => (isMobile || (typeof window !== 'undefined' && window.innerWidth < 768) ? 'list' : 'kanban')); // 'kanban' | 'list'
  const [dragOverCol, setDragOverCol] = useState(null);
  const [isAddModalOpen, setIsAddModalOpen] = useState(false);
  const [pendingDeleteHw, setPendingDeleteHw] = useState(null);
  const [pendingDeleteBulk, setPendingDeleteBulk] = useState(null);

  const { dialogRef: addModalRef } = useModalA11y({
    isOpen: isAddModalOpen,
    onClose: () => setIsAddModalOpen(false),
  });

  // Add assignment form
  const [newTitle, setNewTitle] = useState('');
  const [newCourse, setNewCourse] = useState(courses[0]?.name || '資料與檔案結構');
  const [newDueDate, setNewDueDate] = useState('');
  const [newDesc, setNewDesc] = useState('');
  const [newLink, setNewLink] = useState('');

  // 自動過濾非課業行政雜訊
  const cleanAssignments = useMemo(() => {
    return (Array.isArray(assignments) ? assignments : []).filter((hw) => !isNoiseAssignment(hw));
  }, [assignments]);

  const courseList = useMemo(() => {
    const set = new Set();
    cleanAssignments.forEach((a) => { if (a.course) set.add(a.course); });
    return ['ALL', ...Array.from(set)];
  }, [cleanAssignments]);

  const filteredAssignments = useMemo(() => {
    const q = searchQuery.trim().toLowerCase();
    return cleanAssignments
      .filter((item) => {
        if (selectedCourse !== 'ALL' && item.course !== selectedCourse) return false;
        if (q && !`${item.title} ${item.course} ${item.description || ''}`.toLowerCase().includes(q)) return false;
        return true;
      })
      .sort((a, b) => {
        const da = diffDaysFromToday(a.dueDate);
        const db = diffDaysFromToday(b.dueDate);
        if (a.status === 'completed' && b.status === 'completed') {
          return (db ?? -999) - (da ?? -999);
        }
        return (da ?? 999) - (db ?? 999);
      });
  }, [cleanAssignments, selectedCourse, searchQuery]);

  const columns = useMemo(() => ({
    pending: {
      title: '待開始',
      badgeColor: 'badge-amber',
      items: filteredAssignments.filter((a) => !a.status || a.status === 'pending'),
    },
    in_progress: {
      title: '進行中',
      badgeColor: 'badge-blue',
      items: filteredAssignments.filter((a) => a.status === 'in_progress'),
    },
    completed: {
      title: '已完成',
      badgeColor: 'badge-green',
      items: filteredAssignments.filter((a) => a.status === 'completed'),
    },
  }), [filteredAssignments]);

  const getDeadlineBadge = (dueDate, completed, grade) => {
    if (completed) {
      return (
        <span className="badge-chip badge-green">
          <CheckCircle2 size={12} /> {grade ? `得分 ${grade}` : '已完成'}
        </span>
      );
    }
    const diffDays = diffDaysFromToday(dueDate);
    if (diffDays === null) return null;
    if (diffDays < 0) {
      return <span className="badge-chip badge-pink"><AlertTriangle size={12} /> 逾期 {Math.abs(diffDays)} 天</span>;
    }
    if (diffDays === 0) {
      return <span className="badge-chip badge-pink"><Clock size={12} /> 今天截止</span>;
    }
    if (diffDays <= 3) {
      return <span className="badge-chip badge-amber"><Clock size={12} /> 倒數 {diffDays} 天</span>;
    }
    return <span className="badge-chip badge-blue"><Clock size={12} /> 剩 {diffDays} 天</span>;
  };

  const hasActiveFilter = selectedCourse !== 'ALL' || Boolean(searchQuery.trim());
  const bulkTargetItems = hasActiveFilter ? filteredAssignments : cleanAssignments;

  const handleRequestBulkDelete = () => {
    if (bulkTargetItems.length === 0) return;
    let pendingCount = 0;
    let inProgressCount = 0;
    let completedCount = 0;
    for (const item of bulkTargetItems) {
      if (item.status === 'completed') completedCount++;
      else if (item.status === 'in_progress') inProgressCount++;
      else pendingCount++;
    }
    setPendingDeleteBulk({
      ids: bulkTargetItems.map((item) => item.id).filter(Boolean),
      count: bulkTargetItems.length,
      isFiltered: hasActiveFilter,
      pendingCount,
      inProgressCount,
      completedCount,
    });
  };

  const handleDeleteItem = (e, hw) => {
    e.stopPropagation();
    setPendingDeleteHw(hw);
  };

  const handleAddSubmit = (e) => {
    e.preventDefault();
    if (!newTitle.trim()) return;
    onAddAssignment?.({
      id: `hw-custom-${Date.now()}`,
      course: newCourse || '自訂科目',
      title: newTitle.trim(),
      dueDate: newDueDate || '',
      status: 'pending',
      grade: '',
      description: newDesc.trim(),
      link: newLink.trim() || null,
      promptFile: null,
      deliverableFile: null,
    });
    setNewTitle('');
    setNewDueDate('');
    setNewDesc('');
    setNewLink('');
    setIsAddModalOpen(false);
  };

  const handleDrop = (e, statusKey) => {
    e.preventDefault();
    setDragOverCol(null);
    const hwId = e.dataTransfer.getData('text/plain');
    if (hwId) onChangeStatus?.(hwId, statusKey);
  };

  const renderCard = (hw) => {
    const isCompleted = hw.status === 'completed';
    const isInProgress = hw.status === 'in_progress';
    const daysLeft = diffDaysFromToday(hw.dueDate);
    const isOverdue = !isCompleted && daysLeft !== null && daysLeft < 0;

    return (
      <div
        key={hw.id}
        className="assignment-card"
        draggable
        onDragStart={(e) => {
          e.dataTransfer.setData('text/plain', hw.id);
          e.dataTransfer.effectAllowed = 'move';
        }}
        style={{
          opacity: isCompleted ? 0.72 : 1,
          borderLeft: `4px solid ${isCompleted ? 'var(--accent-emerald)' : isOverdue ? 'var(--accent-danger)' : isInProgress ? 'var(--accent-primary)' : 'var(--accent-amber)'}`,
        }}
      >
        <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start', gap: '6px' }}>
          <span className="badge-chip badge-blue">{hw.course}</span>
          <div style={{ display: 'flex', alignItems: 'center', gap: '5px' }}>
            {getDeadlineBadge(hw.dueDate, isCompleted, hw.grade)}
            <button
              type="button"
              className="icon-ghost-btn danger"
              onClick={(e) => handleDeleteItem(e, hw)}
              title="移除並忽略此作業"
              aria-label={`移除作業「${hw.title}」`}
            >
              <Trash2 size={13} />
            </button>
          </div>
        </div>

        <div className="assignment-title">{hw.title}</div>
        {hw.description && <div className="assignment-desc">{hw.description}</div>}

        {/* 檔案與 eeclass 直連 */}
        <div style={{ display: 'flex', gap: '6px', flexWrap: 'wrap' }}>
          {hw.link && (
            <button
              type="button"
              className="btn btn-secondary btn-xs"
              onClick={(e) => { e.stopPropagation(); openExternalUrl(hw.link); }}
            >
              <ExternalLink size={12} /> 開啟 eeclass
            </button>
          )}
          {hw.promptFile && (
            <button
              type="button"
              className="btn btn-secondary btn-xs"
              onClick={(e) => {
                e.stopPropagation();
                onPreviewFile?.({ title: `${hw.title} - 題目說明`, path: hw.promptFile, course: hw.course });
              }}
            >
              <FileText size={12} /> 題目
            </button>
          )}
          {hw.deliverableFile && (
            <button
              type="button"
              className="btn btn-primary btn-xs"
              onClick={(e) => {
                e.stopPropagation();
                onPreviewFile?.({ title: `${hw.title} - 解答/成果`, path: hw.deliverableFile, course: hw.course });
              }}
            >
              <Sparkles size={12} /> 檢視成果
            </button>
          )}
        </div>

        {/* 底部狀態切換 */}
        <div className="assignment-footer">
          <span style={{ fontSize: '0.75rem', color: 'var(--text-muted)', fontVariantNumeric: 'tabular-nums' }}>
            {hw.dueDate ? `期限 ${hw.dueDate}` : '未設截止日'}
          </span>

          <div style={{ display: 'flex', gap: '6px' }}>
            {!isCompleted && !isInProgress && (
              <button
                type="button"
                className="btn btn-secondary btn-xs"
                onClick={() => onChangeStatus?.(hw.id, 'in_progress')}
                title="移至進行中"
              >
                <Play size={11} /> 進行中
              </button>
            )}
            {!isCompleted ? (
              <button
                type="button"
                className="btn btn-secondary btn-xs"
                onClick={() => onChangeStatus?.(hw.id, 'completed')}
                style={{ borderColor: 'var(--accent-emerald)', color: 'var(--accent-emerald)' }}
              >
                <CheckCircle2 size={12} /> 完成
              </button>
            ) : (
              <button
                type="button"
                className="btn btn-secondary btn-xs"
                onClick={() => onChangeStatus?.(hw.id, 'pending')}
                title="改回未完成"
              >
                <RotateCcw size={11} /> 重開
              </button>
            )}
          </div>
        </div>
      </div>
    );
  };

  return (
    <div className="assignments-container">
      {/* Toolbar */}
      <div className="filter-bar">
        <div style={{ display: 'flex', alignItems: 'center', gap: '8px', flexWrap: 'wrap' }}>
          <div style={{ position: 'relative' }}>
            <Search size={14} style={{ position: 'absolute', left: '11px', top: '50%', transform: 'translateY(-50%)', color: 'var(--text-dim)' }} />
            <input
              id="hw-search-input"
              name="hw-search"
              type="text"
              className="form-control"
              placeholder="搜尋作業名稱或科目..."
              aria-label="搜尋作業名稱或科目"
              value={searchQuery}
              onChange={(e) => setSearchQuery(e.target.value)}
              style={{ paddingLeft: '32px', height: '36px', width: '210px', borderRadius: 'var(--radius-pill)', fontSize: '0.84rem' }}
            />
          </div>

          {courseList.length > 6 ? (
            <select
              className="compact-filter-select"
              aria-label="篩選作業科目"
              value={selectedCourse}
              onChange={(e) => setSelectedCourse(e.target.value)}
            >
              {courseList.map((c) => (
                <option key={c} value={c}>
                  {c === 'ALL' ? `全部科目 (${cleanAssignments.length})` : c}
                </option>
              ))}
            </select>
          ) : (
            <SlidingContainer
              className="nav-pills"
              activeKey={selectedCourse}
              deps={[courseList.length]}
              indicatorClassName="sliding-pill-indicator pill-slider"
              style={{ padding: '3px', flexWrap: 'wrap' }}
            >
              {courseList.map((c) => (
                <button
                  key={c}
                  type="button"
                  className={`nav-pill-btn ${selectedCourse === c ? 'active' : ''}`}
                  onClick={() => setSelectedCourse(c)}
                  style={{ fontSize: '0.78rem', padding: '0.35rem 0.75rem' }}
                >
                  {c === 'ALL' ? `全部 (${cleanAssignments.length})` : c}
                </button>
              ))}
            </SlidingContainer>
          )}
        </div>

        <div style={{ display: 'flex', gap: '8px', alignItems: 'center', marginLeft: 'auto' }}>
          <SlidingContainer
            className="nav-pills"
            activeKey={viewMode}
            indicatorClassName="sliding-pill-indicator pill-slider"
            style={{ padding: '3px' }}
          >
            <button
              type="button"
              className={`nav-pill-btn ${viewMode === 'kanban' ? 'active' : ''}`}
              onClick={() => setViewMode('kanban')}
              style={{ fontSize: '0.78rem', padding: '0.35rem 0.75rem' }}
            >
              看板
            </button>
            <button
              type="button"
              className={`nav-pill-btn ${viewMode === 'list' ? 'active' : ''}`}
              onClick={() => setViewMode('list')}
              style={{ fontSize: '0.78rem', padding: '0.35rem 0.75rem' }}
            >
              清單
            </button>
          </SlidingContainer>

          {cleanAssignments.length > 0 && (
            <button
              type="button"
              className="btn btn-danger-outline btn-sm"
              onClick={handleRequestBulkDelete}
              disabled={bulkTargetItems.length === 0}
              title={hasActiveFilter ? `移除目前篩選的 ${bulkTargetItems.length} 項作業` : `一次移除全部 ${cleanAssignments.length} 項作業`}
            >
              <Trash2 size={14} />
              {hasActiveFilter ? `移除篩選 (${bulkTargetItems.length})` : `移除全部 (${cleanAssignments.length})`}
            </button>
          )}

          <button type="button" className="btn btn-primary btn-sm" onClick={() => setIsAddModalOpen(true)}>
            <Plus size={15} /> 新增作業
          </button>
        </div>
      </div>

      {/* Kanban / List */}
      {viewMode === 'kanban' ? (
        <div className="kanban-board">
          {Object.entries(columns).map(([colKey, col]) => (
            <div
              key={colKey}
              className={`kanban-column ${dragOverCol === colKey ? 'drag-over' : ''}`}
              onDragOver={(e) => { e.preventDefault(); if (dragOverCol !== colKey) setDragOverCol(colKey); }}
              onDragLeave={() => setDragOverCol(null)}
              onDrop={(e) => handleDrop(e, colKey)}
            >
              <div className="kanban-column-header">
                <div className="column-title-wrap">
                  <span className={`badge-chip ${col.badgeColor}`}>{col.title}</span>
                </div>
                <span className="column-count-badge">{col.items.length}</span>
              </div>

              <div style={{ display: 'flex', flexDirection: 'column', gap: '10px' }}>
                {col.items.length === 0 ? (
                  <div className="empty-mini" style={{ padding: '2rem 1rem' }}>
                    {colKey === 'in_progress' ? '可將作業卡片拖曳至此追蹤進度' : '目前無符合項目'}
                  </div>
                ) : (
                  col.items.map(renderCard)
                )}
              </div>
            </div>
          ))}
        </div>
      ) : (
        <div className="bento-card" style={{ padding: '1rem' }}>
          {filteredAssignments.length === 0 ? (
            <div className="empty-mini" style={{ padding: '3rem' }}>目前無符合條件之作業</div>
          ) : (
            <div style={{ display: 'flex', flexDirection: 'column', gap: '8px' }}>
              {filteredAssignments.map((hw) => {
                const isCompleted = hw.status === 'completed';
                const isInProgress = hw.status === 'in_progress';
                return (
                  <div key={hw.id} className="assignment-list-row">
                    <span className="badge-chip badge-blue" style={{ flexShrink: 0 }}>{hw.course}</span>
                    <div style={{ flex: 1, minWidth: 0 }}>
                      <div style={{ fontWeight: 700, fontSize: '0.9rem', overflow: 'hidden', textOverflow: 'ellipsis', whiteSpace: 'nowrap' }}>
                        {hw.title}
                      </div>
                      {hw.description && (
                        <div style={{ fontSize: '0.76rem', color: 'var(--text-muted)', overflow: 'hidden', textOverflow: 'ellipsis', whiteSpace: 'nowrap' }}>
                          {hw.description}
                        </div>
                      )}
                    </div>
                    <div className="assignment-list-actions">
                      {getDeadlineBadge(hw.dueDate, isCompleted, hw.grade)}
                      {hw.promptFile && (
                        <button
                          type="button"
                          className="btn btn-secondary btn-xs"
                          onClick={() => onPreviewFile?.({ title: `${hw.title} - 題目說明`, path: hw.promptFile, course: hw.course })}
                        >
                          <FileText size={12} /> 題目
                        </button>
                      )}
                      {hw.deliverableFile && (
                        <button
                          type="button"
                          className="btn btn-primary btn-xs"
                          onClick={() => onPreviewFile?.({ title: `${hw.title} - 解答/成果`, path: hw.deliverableFile, course: hw.course })}
                        >
                          <Sparkles size={12} /> 成果
                        </button>
                      )}
                      {hw.link && (
                        <button
                          type="button"
                          className="icon-ghost-btn"
                          onClick={() => openExternalUrl(hw.link)}
                          title="開啟 eeclass"
                          aria-label={`開啟 ${hw.title} 的 eeclass 繳交頁`}
                        >
                          <ExternalLink size={14} />
                        </button>
                      )}
                      {!isCompleted && !isInProgress && (
                        <button
                          type="button"
                          className="btn btn-secondary btn-xs"
                          onClick={() => onChangeStatus?.(hw.id, 'in_progress')}
                          title="移至進行中"
                        >
                          <Play size={11} /> 進行中
                        </button>
                      )}
                      {!isCompleted ? (
                        <button type="button" className="btn btn-secondary btn-xs" onClick={() => onChangeStatus?.(hw.id, 'completed')}>
                          <CheckCircle2 size={12} /> 完成
                        </button>
                      ) : (
                        <button type="button" className="btn btn-secondary btn-xs" onClick={() => onChangeStatus?.(hw.id, 'pending')}>
                          <RotateCcw size={12} /> 重開
                        </button>
                      )}
                      <button
                        type="button"
                        className="icon-ghost-btn danger"
                        onClick={(e) => handleDeleteItem(e, hw)}
                        title="移除"
                        aria-label={`移除作業「${hw.title}」`}
                      >
                        <Trash2 size={14} />
                      </button>
                    </div>
                  </div>
                );
              })}
            </div>
          )}
        </div>
      )}

      {/* 新增作業彈窗（Portal 至 document.body 確保始終於視窗正中央） */}
      {isAddModalOpen && typeof document !== 'undefined' && createPortal(
        <div className="modal-overlay" onClick={() => setIsAddModalOpen(false)}>
          <div
            ref={addModalRef}
            role="dialog"
            aria-modal="true"
            aria-labelledby="add-assignment-title"
            tabIndex={-1}
            className="modal-content"
            style={{ maxWidth: '500px' }}
            onClick={(e) => e.stopPropagation()}
          >
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '1.15rem' }}>
              <h2 id="add-assignment-title" className="modal-title" style={{ margin: 0 }}>新增作業任務</h2>
              <button type="button" className="btn btn-secondary btn-icon-sm" onClick={() => setIsAddModalOpen(false)} aria-label="關閉新增作業視窗">
                <X size={16} />
              </button>
            </div>
            <form onSubmit={handleAddSubmit}>
              <div className="form-group">
                <label htmlFor="hw-new-title">作業名稱 *</label>
                <input id="hw-new-title" type="text" className="form-control" required value={newTitle} onChange={(e) => setNewTitle(e.target.value)} placeholder="例如：作業系統 Ch6 排程實作" />
              </div>
              <div className="form-grid-2">
                <div className="form-group">
                  <label htmlFor="hw-new-course">所屬科目</label>
                  <select id="hw-new-course" className="form-control" value={newCourse} onChange={(e) => setNewCourse(e.target.value)}>
                    {(courses || []).map((c) => (
                      <option key={c.id || c.name} value={c.name}>{c.name}</option>
                    ))}
                  </select>
                </div>
                <div className="form-group">
                  <label htmlFor="hw-new-due">截止日期</label>
                  <input id="hw-new-due" type="date" className="form-control" value={newDueDate} onChange={(e) => setNewDueDate(e.target.value)} />
                </div>
              </div>
              <div className="form-group">
                <label htmlFor="hw-new-desc">備註說明</label>
                <input id="hw-new-desc" type="text" className="form-control" value={newDesc} onChange={(e) => setNewDesc(e.target.value)} placeholder="繳交格式、補交規定或重點備註..." />
              </div>
              <div className="form-group">
                <label htmlFor="hw-new-link">繳交連結（選填）</label>
                <input id="hw-new-link" type="url" className="form-control" value={newLink} onChange={(e) => setNewLink(e.target.value)} placeholder="https://ncueeclass.ncu.edu.tw/..." />
              </div>
              <div style={{ display: 'flex', justifyContent: 'flex-end', gap: '10px', marginTop: '1.25rem' }}>
                <button type="button" className="btn btn-secondary" onClick={() => setIsAddModalOpen(false)}>取消</button>
                <button type="submit" className="btn btn-primary">建立作業</button>
              </div>
            </form>
          </div>
        </div>,
        document.body
      )}

      <ConfirmDialog
        isOpen={Boolean(pendingDeleteHw)}
        title="移除並忽略此作業？"
        message={pendingDeleteHw ? `確定要移除「${pendingDeleteHw.title}」嗎？\n移除後將自動加入忽略清單，下次同步 eeclass 不會再復活。` : ''}
        confirmLabel="確認移除"
        danger
        onCancel={() => setPendingDeleteHw(null)}
        onConfirm={() => {
          const id = pendingDeleteHw?.id;
          setPendingDeleteHw(null);
          if (id) onDeleteAssignment?.(id);
        }}
      />

      <ConfirmDialog
        isOpen={Boolean(pendingDeleteBulk)}
        title={pendingDeleteBulk?.isFiltered ? `移除目前篩選的 ${pendingDeleteBulk.count} 項作業？` : `一次移除全部 ${pendingDeleteBulk?.count || 0} 項作業？`}
        message={
          pendingDeleteBulk
            ? `確定要一次移除這 ${pendingDeleteBulk.count} 項作業嗎？（待開始 ${pendingDeleteBulk.pendingCount}、進行中 ${pendingDeleteBulk.inProgressCount}、已完成 ${pendingDeleteBulk.completedCount}）\n移除後將全部加入忽略清單，下次同步 eeclass 不會再復活；移除後可於底部提示點擊「復原」。`
            : ''
        }
        confirmLabel={pendingDeleteBulk?.isFiltered ? `確認移除 (${pendingDeleteBulk.count})` : '確認全部移除'}
        danger
        onCancel={() => setPendingDeleteBulk(null)}
        onConfirm={() => {
          const ids = pendingDeleteBulk?.ids || [];
          setPendingDeleteBulk(null);
          if (ids.length > 0) {
            onDeleteAllAssignments?.(ids);
          }
        }}
      />
    </div>
  );
}
