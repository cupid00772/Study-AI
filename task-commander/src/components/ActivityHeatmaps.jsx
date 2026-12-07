import { memo, useMemo, useState, useRef, useEffect, useCallback } from 'react';
import { createPortal } from 'react-dom';
import {
  Flame,
  Radiation,
  RefreshCw,
  FolderOpen,
  X,
} from 'lucide-react';
import {
  WEEKDAY_ZH,
  buildRollingYearGrid,
  formatStudyDuration,
  getStudyLevel,
  getNukeLevel,
  computeStudySummary,
  computeNukeSummary,
} from '../utils/heatmapUtils';
import { getLocalDateKey, parseLocalDate } from '../utils/academicUtils';

const LEGEND_LEVELS = [0, 1, 2, 3, 4];
const EMPTY_OBJ = {};

const HeatmapGrid = memo(function HeatmapGrid({
  grid,
  palette, // 'green' | 'red'
  valuesMap,
  getLevelFn,
  selectedDateKey,
  onSelectDate,
  onHoverCell,
  onLeaveCell,
  ariaLabel,
}) {
  const scrollRef = useRef(null);

  // On narrow/mobile screens, scroll smoothly to the latest weeks on the right
  useEffect(() => {
    const el = scrollRef.current;
    if (!el) return;
    if (el.scrollWidth > el.clientWidth + 4) {
      el.scrollLeft = el.scrollWidth - el.clientWidth;
    }
  }, [grid.totalWeeks]);

  const monthByCol = useMemo(() => {
    const map = new Map();
    for (const m of grid.monthLabels) {
      map.set(m.col, m.label);
    }
    return map;
  }, [grid.monthLabels]);

  return (
    <div ref={scrollRef} className="hm-scroll-wrap">
      <div
        className="hm-canvas"
        style={{ '--hm-weeks': grid.totalWeeks }}
        role="grid"
        aria-label={ariaLabel}
        onMouseLeave={onLeaveCell}
      >
        {/* Top Month Labels */}
        <div className="hm-months-row" aria-hidden="true">
          <div className="hm-day-axis-spacer" />
          <div className="hm-months-track">
            {grid.weeks.map((_, colIdx) => {
              const label = monthByCol.get(colIdx);
              return (
                <div key={colIdx} className="hm-month-slot">
                  {label ? <span className="hm-month-label">{label}</span> : null}
                </div>
              );
            })}
          </div>
        </div>

        {/* Main 7-row Grid */}
        <div className="hm-body-row">
          <div className="hm-day-axis" aria-hidden="true">
            <span />
            <span>Mon</span>
            <span />
            <span>Wed</span>
            <span />
            <span>Fri</span>
            <span />
          </div>

          <div className="hm-weeks-grid">
            {grid.weeks.map((week, wIdx) => (
              <div key={wIdx} className="hm-week-col">
                {week.map((day) => {
                  if (day.isFuture) {
                    return <div key={day.dateKey} className="hm-cell is-future" aria-hidden="true" />;
                  }
                  const val = Math.max(0, Number(valuesMap?.[day.dateKey]) || 0);
                  const level = getLevelFn(val);
                  const isSelected = selectedDateKey === day.dateKey;
                  return (
                    <button
                      key={day.dateKey}
                      type="button"
                      className={`hm-cell hm-${palette}-l${level} ${day.isToday ? 'is-today' : ''} ${isSelected ? 'is-selected' : ''}`}
                      onMouseEnter={(e) => onHoverCell(e.currentTarget, day, val)}
                      onFocus={(e) => onHoverCell(e.currentTarget, day, val)}
                      onBlur={onLeaveCell}
                      onClick={() => onSelectDate(isSelected ? null : day.dateKey)}
                      aria-label={`${day.dateKey} ${WEEKDAY_ZH[day.weekday]}：${palette === 'green' ? formatStudyDuration(val) : `${val} 顆核彈`}`}
                    />
                  );
                })}
              </div>
            ))}
          </div>
        </div>
      </div>
    </div>
  );
});

function HeatmapTooltip({ tooltip }) {
  if (!tooltip || typeof document === 'undefined' || !document.body) return null;

  const vw = typeof window !== 'undefined' ? window.innerWidth : 1280;
  const clampedX = Math.max(115, Math.min(vw - 115, tooltip.x));
  const placeBelow = tooltip.y < 92;

  return createPortal(
    <div
      className={`hm-tooltip-portal ${placeBelow ? 'is-below' : ''}`}
      style={{
        left: `${clampedX}px`,
        top: `${placeBelow ? tooltip.bottomY + 8 : tooltip.y - 8}px`,
      }}
      role="tooltip"
    >
      <div className="hm-tooltip-date">
        {tooltip.dateKey} ({WEEKDAY_ZH[tooltip.weekday]})
        {tooltip.isToday && <span className="hm-tooltip-today">今日</span>}
      </div>
      <div className={`hm-tooltip-value is-${tooltip.palette}`}>
        {tooltip.primaryText}
      </div>
      {tooltip.details && tooltip.details.length > 0 && (
        <div className="hm-tooltip-details">
          {tooltip.details.slice(0, 5).map((item, idx) => (
            <div key={idx} className="hm-tooltip-detail-row">
              <span className="hm-tooltip-time">{item.time ? item.time.slice(0, 5) : '--:--'}</span>
              <span className="hm-tooltip-vehicle">{item.vehicle || 'Nuclear Strike'}</span>
              {item.totalNukes ? <span className="hm-tooltip-num">#{item.totalNukes}</span> : null}
            </div>
          ))}
          {tooltip.details.length > 5 && (
            <div className="hm-tooltip-more">+{tooltip.details.length - 5} 筆紀錄</div>
          )}
        </div>
      )}
    </div>,
    document.body
  );
}

const ActivityHeatmaps = memo(function ActivityHeatmaps({
  studyLog = EMPTY_OBJ,
  studyMinutesToday = 0,
  dailyStudyGoalMinutes = 60,
  todayIso = '',
  nukeStats = null,
  onRefreshNukeStats,
  onSelectNukeCounterDir,
}) {
  const isElectron = Boolean(window.electronAPI?.isElectron);
  const [selectedStudyDate, setSelectedStudyDate] = useState(null);
  const [selectedNukeDate, setSelectedNukeDate] = useState(null);
  const [isRefreshingNukes, setIsRefreshingNukes] = useState(false);
  const [tooltip, setTooltip] = useState(null);

  const effectiveTodayKey = todayIso || getLocalDateKey();

  const grid = useMemo(
    () => buildRollingYearGrid(parseLocalDate(effectiveTodayKey) || new Date(), 53),
    [effectiveTodayKey]
  );

  const effectiveStudyLog = useMemo(() => {
    const base = studyLog && typeof studyLog === 'object' ? studyLog : EMPTY_OBJ;
    const curToday = Math.max(Number(base[grid.todayKey]) || 0, Number(studyMinutesToday) || 0);
    if (curToday === (Number(base[grid.todayKey]) || 0)) return base;
    return { ...base, [grid.todayKey]: curToday };
  }, [studyLog, studyMinutesToday, grid.todayKey]);

  const studySummary = useMemo(
    () => computeStudySummary(effectiveStudyLog, grid, dailyStudyGoalMinutes),
    [effectiveStudyLog, grid, dailyStudyGoalMinutes]
  );

  const nukeSummary = useMemo(
    () => computeNukeSummary(nukeStats, grid),
    [nukeStats, grid]
  );

  const studyLevelFn = useCallback(
    (mins) => getStudyLevel(mins, dailyStudyGoalMinutes),
    [dailyStudyGoalMinutes]
  );

  const nukeDailyCounts = nukeStats?.dailyCounts || EMPTY_OBJ;
  const nukeDailyDetails = nukeStats?.dailyDetails || EMPTY_OBJ;

  const handleHoverStudy = useCallback((el, day, mins) => {
    const rect = el.getBoundingClientRect();
    setTooltip({
      palette: 'green',
      dateKey: day.dateKey,
      weekday: day.weekday,
      isToday: day.isToday,
      x: rect.left + rect.width / 2,
      y: rect.top,
      bottomY: rect.bottom,
      primaryText: mins > 0
        ? `專注讀書 ${formatStudyDuration(mins)}（${mins} 分鐘）`
        : '當日無讀書紀錄',
      details: null,
    });
  }, []);

  const handleHoverNuke = useCallback((el, day, count) => {
    const rect = el.getBoundingClientRect();
    const details = nukeDailyDetails[day.dateKey] || [];
    setTooltip({
      palette: 'red',
      dateKey: day.dateKey,
      weekday: day.weekday,
      isToday: day.isToday,
      x: rect.left + rect.width / 2,
      y: rect.top,
      bottomY: rect.bottom,
      primaryText: count > 0
        ? `☢ 投擲 ${count} 顆核彈`
        : '當日無核彈紀錄',
      details: count > 0 ? details : null,
    });
  }, [nukeDailyDetails]);

  const handleLeaveCell = useCallback(() => {
    setTooltip(null);
  }, []);

  const handleRefreshClick = async () => {
    if (isRefreshingNukes || !onRefreshNukeStats) return;
    setIsRefreshingNukes(true);
    try {
      await onRefreshNukeStats();
    } finally {
      setIsRefreshingNukes(false);
    }
  };

  const selectedStudyVal = selectedStudyDate ? Math.max(0, Number(effectiveStudyLog[selectedStudyDate]) || 0) : null;
  const selectedNukeVal = selectedNukeDate ? Math.max(0, Number(nukeDailyCounts[selectedNukeDate]) || 0) : null;
  const selectedNukeItems = selectedNukeDate ? (nukeDailyDetails[selectedNukeDate] || []) : [];

  const { l2, l3, l4 } = studySummary.thresholds;

  return (
    <section className="activity-heatmaps-stack" aria-label="年度讀書時間與核彈紀錄熱力圖">
      {/* ===== 1. 每日讀書時間熱力圖（GitHub 經典綠色） ===== */}
      <div className="bento-card heatmap-panel">
        <div className="heatmap-panel-head">
          <div className="heatmap-panel-title-wrap">
            <span className="heatmap-icon-badge is-green">
              <Flame size={15} />
            </span>
            <div>
              <div className="heatmap-headline">
                <strong>近一年讀書 {formatStudyDuration(studySummary.totalMinutes)}</strong>
                <span className="heatmap-sub-badge is-green">今日 {studySummary.todayMinutes} 分</span>
              </div>
              <div className="heatmap-subline">
                活躍 {studySummary.activeDays} 天 · 連續 {studySummary.currentStreak} 天
                {studySummary.maxDayMinutes > 0 && ` · 單日最高 ${formatStudyDuration(studySummary.maxDayMinutes)}`}
              </div>
            </div>
          </div>
          <div className="heatmap-head-meta">
            <span className="heatmap-meta-pill">每日目標 {Math.max(20, Number(dailyStudyGoalMinutes) || 60)} 分</span>
          </div>
        </div>

        <div className="heatmap-frame is-green">
          <HeatmapGrid
            grid={grid}
            palette="green"
            valuesMap={effectiveStudyLog}
            getLevelFn={studyLevelFn}
            selectedDateKey={selectedStudyDate}
            onSelectDate={setSelectedStudyDate}
            onHoverCell={handleHoverStudy}
            onLeaveCell={handleLeaveCell}
            ariaLabel="過去一年每日讀書時間熱力圖"
          />

          <div className="heatmap-footer">
            <div className="heatmap-footer-left">
              {selectedStudyDate ? (
                <span className="heatmap-selected-chip is-green">
                  <strong>{selectedStudyDate}</strong>
                  <span>{selectedStudyVal > 0 ? `讀書 ${formatStudyDuration(selectedStudyVal)}（${selectedStudyVal} 分）` : '無讀書紀錄'}</span>
                  <button
                    type="button"
                    className="heatmap-chip-clear"
                    onClick={() => setSelectedStudyDate(null)}
                    aria-label="清除選取日期"
                  >
                    <X size={11} />
                  </button>
                </span>
              ) : (
                <span>
                  分級門檻：1–{l2 - 1} / {l2}–{l3 - 1} / {l3}–{l4 - 1} / {l4}+ 分鐘（點擊方格鎖定檢視）
                </span>
              )}
            </div>

            <div className="heatmap-legend" aria-label="深淺圖例">
              <span>Less</span>
              {LEGEND_LEVELS.map((lv) => (
                <span key={lv} className={`hm-legend-cell hm-green-l${lv}`} />
              ))}
              <span>More</span>
            </div>
          </div>
        </div>
      </div>

      {/* ===== 2. 每日核彈數熱力圖（猩紅熱度，對應 Counter_obs） ===== */}
      <div className="bento-card heatmap-panel">
        <div className="heatmap-panel-head">
          <div className="heatmap-panel-title-wrap">
            <span className="heatmap-icon-badge is-red">
              <Radiation size={15} />
            </span>
            <div>
              <div className="heatmap-headline">
                <strong>近一年核彈 {nukeSummary.yearNukes} 顆</strong>
                {nukeSummary.totalNukes > 0 && (
                  <span className="heatmap-sub-badge is-red">累計總數 #{nukeSummary.totalNukes}</span>
                )}
                <span className="heatmap-sub-badge is-neutral">今日 {nukeSummary.todayNukes} 顆</span>
              </div>
              <div className="heatmap-subline">
                出核天數 {nukeSummary.activeDays} 天 · 單日最高 {nukeSummary.maxDayNukes} 顆
                {nukeSummary.lastNukeTimestamp && ` · 最近一顆 ${String(nukeSummary.lastNukeTimestamp).slice(0, 16)}`}
              </div>
            </div>
          </div>

          <div className="heatmap-head-meta">
            {onRefreshNukeStats && (
              <button
                type="button"
                className="icon-ghost-btn"
                onClick={handleRefreshClick}
                disabled={isRefreshingNukes}
                title="重新讀取 Counter_obs 核彈紀錄"
                aria-label="重新讀取核彈紀錄"
              >
                <RefreshCw size={13} className={isRefreshingNukes ? 'spin' : ''} />
              </button>
            )}
            {isElectron && onSelectNukeCounterDir && (
              <button
                type="button"
                className="icon-ghost-btn"
                onClick={onSelectNukeCounterDir}
                title={nukeSummary.dir ? `資料來源：${nukeSummary.dir}（點擊變更資料夾）` : '選擇 Counter_obs 資料夾'}
                aria-label="設定 Counter_obs 資料夾路徑"
              >
                <FolderOpen size={13} />
              </button>
            )}
          </div>
        </div>

        <div className="heatmap-frame is-red">
          <HeatmapGrid
            grid={grid}
            palette="red"
            valuesMap={nukeDailyCounts}
            getLevelFn={getNukeLevel}
            selectedDateKey={selectedNukeDate}
            onSelectDate={setSelectedNukeDate}
            onHoverCell={handleHoverNuke}
            onLeaveCell={handleLeaveCell}
            ariaLabel="過去一年每日核彈數量熱力圖"
          />

          <div className="heatmap-footer">
            <div className="heatmap-footer-left">
              {selectedNukeDate ? (
                <span className="heatmap-selected-chip is-red">
                  <strong>{selectedNukeDate}</strong>
                  {selectedNukeVal > 0 ? (
                    <span>
                      ☢ {selectedNukeVal} 顆
                      {selectedNukeItems.length > 0 && (
                        <span className="heatmap-selected-vehicles">
                          {' '}（{selectedNukeItems.map((it) => `${it.time ? it.time.slice(0, 5) : ''} ${it.vehicle || ''}`.trim()).join(' · ')}）
                        </span>
                      )}
                    </span>
                  ) : (
                    <span>無核彈紀錄</span>
                  )}
                  <button
                    type="button"
                    className="heatmap-chip-clear"
                    onClick={() => setSelectedNukeDate(null)}
                    aria-label="清除選取日期"
                  >
                    <X size={11} />
                  </button>
                </span>
              ) : nukeSummary.available ? (
                <span>
                  資料來源：Counter_obs（即時同步） · 分級：0 / 1 / 2 / 3 / 4+ 顆
                </span>
              ) : (
                <span className="heatmap-disconnected-hint">
                  尚未偵測到 Counter_obs 紀錄檔
                  {isElectron && onSelectNukeCounterDir && (
                    <button
                      type="button"
                      className="link-btn"
                      onClick={onSelectNukeCounterDir}
                      style={{ marginLeft: '6px' }}
                    >
                      選擇資料夾
                    </button>
                  )}
                </span>
              )}
            </div>

            <div className="heatmap-legend" aria-label="深淺圖例">
              <span>Less</span>
              {LEGEND_LEVELS.map((lv) => (
                <span key={lv} className={`hm-legend-cell hm-red-l${lv}`} />
              ))}
              <span>More</span>
            </div>
          </div>
        </div>
      </div>

      <HeatmapTooltip tooltip={tooltip} />
    </section>
  );
});

export default ActivityHeatmaps;
