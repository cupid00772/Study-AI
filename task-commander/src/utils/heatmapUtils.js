import { getLocalDateKey } from './academicUtils.js';

export const MONTH_SHORT_NAMES = [
  'Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun',
  'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec',
];

export const WEEKDAY_ZH = ['週日', '週一', '週二', '週三', '週四', '週五', '週六'];

function addLocalDays(baseDate, offsetDays) {
  return new Date(baseDate.getFullYear(), baseDate.getMonth(), baseDate.getDate() + offsetDays);
}

/**
 * Builds a GitHub-style rolling contribution calendar grid (default 53 columns x 7 rows, Sun..Sat)
 * ending on today's local date. Future slots in the final column are marked `isFuture: true`.
 */
export function buildRollingYearGrid(todayInput = new Date(), totalWeeks = 53) {
  const today = new Date(todayInput.getFullYear(), todayInput.getMonth(), todayInput.getDate());
  const todayKey = getLocalDateKey(today);
  const endWeekSunday = addLocalDays(today, -today.getDay());
  const startDate = addLocalDays(endWeekSunday, -(totalWeeks - 1) * 7);

  const weeks = [];
  const monthLabels = [];
  let lastLabeledCol = -99;

  for (let w = 0; w < totalWeeks; w++) {
    const days = [];
    let firstOfMonthIdx = -1;

    for (let d = 0; d < 7; d++) {
      const dateObj = addLocalDays(startDate, w * 7 + d);
      const dateKey = getLocalDateKey(dateObj);
      const isFuture = dateObj.getTime() > today.getTime();
      const isToday = dateKey === todayKey;
      if (!isFuture && dateObj.getDate() === 1 && firstOfMonthIdx === -1) {
        firstOfMonthIdx = dateObj.getMonth();
      }
      days.push({
        dateKey,
        year: dateObj.getFullYear(),
        month: dateObj.getMonth(),
        day: dateObj.getDate(),
        weekday: d,
        isFuture,
        isToday,
      });
    }

    weeks.push(days);

    if (w === 0) {
      // Only label col 0 if month 1 doesn't start immediately on col 1
      const firstDayMonth = days[0].month;
      const col1HasMonthStart = (() => {
        const nextSun = addLocalDays(startDate, 7);
        for (let d = 0; d < 7; d++) {
          const dt = addLocalDays(nextSun, d);
          if (dt.getDate() === 1) return true;
        }
        return false;
      })();
      if (!col1HasMonthStart) {
        monthLabels.push({ col: 0, label: MONTH_SHORT_NAMES[firstDayMonth] });
        lastLabeledCol = 0;
      }
    } else if (firstOfMonthIdx !== -1 && w - lastLabeledCol >= 2) {
      monthLabels.push({ col: w, label: MONTH_SHORT_NAMES[firstOfMonthIdx] });
      lastLabeledCol = w;
    }
  }

  return {
    weeks,
    monthLabels,
    todayKey,
    totalWeeks,
    startDateKey: weeks[0]?.[0]?.dateKey || todayKey,
    endDateKey: todayKey,
  };
}

export function formatStudyDuration(minutes) {
  const total = Math.max(0, Math.round(Number(minutes) || 0));
  if (total === 0) return '0 分鐘';
  if (total < 60) return `${total} 分鐘`;
  const h = Math.floor(total / 60);
  const rem = total % 60;
  return rem === 0 ? `${h} 小時` : `${h} 小時 ${rem} 分`;
}

export function getStudyThresholds(dailyGoalMinutes = 60) {
  const goal = Math.max(20, Math.round(Number(dailyGoalMinutes) || 60));
  const l2 = Math.max(10, Math.round(goal * 0.5));
  const l3 = goal;
  const l4 = goal * 2;
  return { l2, l3, l4 };
}

export function getStudyLevel(minutes, dailyGoalMinutes = 60) {
  const val = Number(minutes) || 0;
  if (val <= 0) return 0;
  const { l2, l3, l4 } = getStudyThresholds(dailyGoalMinutes);
  if (val < l2) return 1;
  if (val < l3) return 2;
  if (val < l4) return 3;
  return 4;
}

export function getNukeLevel(count) {
  const val = Number(count) || 0;
  if (val <= 0) return 0;
  if (val === 1) return 1;
  if (val === 2) return 2;
  if (val === 3) return 3;
  return 4;
}

export function computeStudySummary(studyLog = {}, grid, dailyGoalMinutes = 60) {
  const log = studyLog && typeof studyLog === 'object' ? studyLog : {};
  let totalMinutes = 0;
  let activeDays = 0;
  let maxDayMinutes = 0;
  let maxDayDate = null;

  for (const week of grid.weeks) {
    for (const cell of week) {
      if (cell.isFuture) continue;
      const mins = Math.max(0, Number(log[cell.dateKey]) || 0);
      if (mins > 0) {
        totalMinutes += mins;
        activeDays += 1;
        if (mins > maxDayMinutes) {
          maxDayMinutes = mins;
          maxDayDate = cell.dateKey;
        }
      }
    }
  }

  // Current streak ending today (or yesterday if today hasn't started yet)
  let currentStreak = 0;
  const today = new Date();
  let cursor = new Date(today.getFullYear(), today.getMonth(), today.getDate());
  if ((Number(log[getLocalDateKey(cursor)]) || 0) <= 0) {
    cursor = addLocalDays(cursor, -1);
  }
  for (let i = 0; i < 370; i++) {
    const key = getLocalDateKey(cursor);
    if ((Number(log[key]) || 0) > 0) {
      currentStreak += 1;
      cursor = addLocalDays(cursor, -1);
    } else {
      break;
    }
  }

  return {
    totalMinutes,
    activeDays,
    maxDayMinutes,
    maxDayDate,
    todayMinutes: Math.max(0, Number(log[grid.todayKey]) || 0),
    currentStreak,
    thresholds: getStudyThresholds(dailyGoalMinutes),
  };
}

export function computeNukeSummary(nukeStats = null, grid) {
  const dailyCounts = nukeStats?.dailyCounts && typeof nukeStats.dailyCounts === 'object'
    ? nukeStats.dailyCounts
    : {};
  let yearNukes = 0;
  let activeDays = 0;
  let maxDayNukes = 0;
  let maxDayDate = null;

  for (const week of grid.weeks) {
    for (const cell of week) {
      if (cell.isFuture) continue;
      const cnt = Math.max(0, Number(dailyCounts[cell.dateKey]) || 0);
      if (cnt > 0) {
        yearNukes += cnt;
        activeDays += 1;
        if (cnt > maxDayNukes) {
          maxDayNukes = cnt;
          maxDayDate = cell.dateKey;
        }
      }
    }
  }

  return {
    yearNukes,
    activeDays,
    maxDayNukes,
    maxDayDate,
    todayNukes: Math.max(0, Number(dailyCounts[grid.todayKey]) || 0),
    totalNukes: Math.max(Number(nukeStats?.totalNukes) || 0, yearNukes),
    lastNukeTimestamp: nukeStats?.lastNukeTimestamp || null,
    available: Boolean(nukeStats?.available),
    dir: nukeStats?.dir || '',
  };
}
