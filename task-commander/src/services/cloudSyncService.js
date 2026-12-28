import {
  getSupabaseClient,
  getResolvedCloudConfig,
  getCloudAuthState,
  getCachedCloudAuthState,
  getDeviceId,
} from './supabaseClient';
import { normalizeAssetPath, setAssetManifest } from './cloudAssetService';

export const SYNC_KEYS = {
  COURSES: 'tracker_courses',
  ASSIGNMENTS: 'tracker_assignments',
  EXAMS: 'tracker_exams',
  DELIVERABLES: 'tracker_deliverables',
  EECLASS: 'tracker_eeclass',
  TASKS: 'user_tasks',
  REMINDERS: 'user_reminders',
  STUDY_LOG: 'user_study_log',
  NUKE_LOG: 'user_nuke_log',
  STICKY_NOTES: 'user_sticky_notes',
  GRADUATION_CREDITS: 'user_graduation_credits',
  FLASHCARDS: 'user_flashcards',
  READING_POSITIONS: 'user_reading_positions',
  HTML_STATES: 'user_html_states',
  ARENA_STATE: 'user_arena_state',
  ASSET_MANIFEST: 'asset_manifest',
};

const DOCS_CACHE_KEY = 'tc_cloud_docs_cache_v1';
const DOCS_VERSIONS_KEY = 'tc_cloud_versions_v1';
const PENDING_WRITES_KEY = 'tc_cloud_pending_writes_v1';
const BROADCAST_EVENT = 'doc_sync';
const BROADCAST_INLINE_MAX_BYTES = 56 * 1024;

const debounceTimers = new Map();
const pendingDebouncedPayloads = new Map();
const statusListeners = new Set();
const lastSyncedDigests = new Map();
let memoryCache = null;
let memoryVersions = null;
let cacheFlushTimer = null;
let realtimeChannel = null;
let realtimeSubscribedOnce = false;
let hasRealtimeSubscribed = false;

let syncStatus = {
  status: 'idle', // 'unconfigured' | 'idle' | 'syncing' | 'synced' | 'readonly' | 'offline' | 'error'
  lastSyncedAt: null,
  pendingCount: 0,
  error: null,
  canWrite: false,
  configured: false,
};

function emitStatus(patch) {
  syncStatus = { ...syncStatus, ...patch };
  statusListeners.forEach((cb) => {
    try { cb(syncStatus); } catch {}
  });
}

export function getSyncStatus() {
  return syncStatus;
}

export function subscribeSyncStatus(cb) {
  statusListeners.add(cb);
  cb(syncStatus);
  return () => statusListeners.delete(cb);
}

function computeFastDigest(payload) {
  let str = '';
  try {
    if (payload && typeof payload === 'object' && !Array.isArray(payload) && 'updatedAt' in payload) {
      const { updatedAt: _ignoredUpdatedAt, ...contentOnly } = payload;
      str = JSON.stringify(contentOnly);
    } else {
      str = JSON.stringify(payload);
    }
  } catch {
    return '';
  }
  let h1 = 0x811c9dc5;
  let h2 = 0x9e3779b9;
  for (let i = 0; i < str.length; i += 1) {
    const c = str.charCodeAt(i);
    h1 = Math.imul(h1 ^ c, 0x01000193) >>> 0;
    h2 = Math.imul(h2 ^ c, 0x85ebca6b) >>> 0;
  }
  return `${str.length}:${h1.toString(16)}:${h2.toString(16)}`;
}

function readLocalCache() {
  if (memoryCache) return memoryCache;
  try {
    const raw = localStorage.getItem(DOCS_CACHE_KEY);
    memoryCache = raw ? JSON.parse(raw) : {};
  } catch {
    memoryCache = {};
  }
  return memoryCache;
}

function readLocalVersions() {
  if (memoryVersions) return memoryVersions;
  try {
    const raw = localStorage.getItem(DOCS_VERSIONS_KEY);
    memoryVersions = raw ? JSON.parse(raw) : {};
  } catch {
    memoryVersions = {};
  }
  return memoryVersions;
}

function flushLocalCacheToStorage() {
  if (cacheFlushTimer) {
    clearTimeout(cacheFlushTimer);
    cacheFlushTimer = null;
  }
  try {
    if (memoryCache) {
      localStorage.setItem(DOCS_CACHE_KEY, JSON.stringify(memoryCache));
    }
    if (memoryVersions) {
      localStorage.setItem(DOCS_VERSIONS_KEY, JSON.stringify(memoryVersions));
    }
  } catch {}
}

function scheduleCacheFlush() {
  if (cacheFlushTimer) return;
  cacheFlushTimer = setTimeout(() => {
    flushLocalCacheToStorage();
  }, 450);
}

function writeLocalCache(key, payload, versionMeta = null) {
  const all = readLocalCache();
  all[key] = { payload, cachedAt: new Date().toISOString() };
  if (versionMeta && (versionMeta.version !== undefined || versionMeta.updated_at)) {
    const versions = readLocalVersions();
    const prev = versions[key] || {};
    versions[key] = {
      version: versionMeta.version !== undefined ? Number(versionMeta.version) : prev.version,
      updated_at: versionMeta.updated_at || prev.updated_at || null,
    };
  }
  scheduleCacheFlush();
}

export function getCachedCloudDocs() {
  const raw = readLocalCache();
  const out = {};
  for (const [k, v] of Object.entries(raw)) {
    if (v && v.payload !== undefined) out[k] = v.payload;
  }
  return out;
}

export function getCachedCloudVersions() {
  return { ...readLocalVersions() };
}

export function hasLocalChangeSinceSync(key, payload) {
  const prev = lastSyncedDigests.get(key);
  if (!prev) return true;
  return computeFastDigest(payload) !== prev;
}

export function markDocSynced(key, payload, versionMeta = null) {
  const digest = computeFastDigest(payload);
  if (digest) lastSyncedDigests.set(key, digest);
  writeLocalCache(key, payload, versionMeta);
}

function readPendingWrites() {
  try {
    const raw = localStorage.getItem(PENDING_WRITES_KEY);
    return raw ? JSON.parse(raw) : {};
  } catch {
    return {};
  }
}

function savePendingWrites(map) {
  try {
    localStorage.setItem(PENDING_WRITES_KEY, JSON.stringify(map));
  } catch {}
  emitStatus({ pendingCount: Object.keys(map).length });
}

// ============================================================================
// Domain Split & Smart Merge Helpers
// ============================================================================

export function splitTrackerToBuckets(tracker = {}) {
  const now = new Date().toISOString();
  return {
    [SYNC_KEYS.COURSES]: {
      academic_year: tracker.academic_year || '115',
      current_semester: tracker.current_semester || '115-1',
      semesters: Array.isArray(tracker.semesters) ? tracker.semesters : undefined,
      courses: Array.isArray(tracker.courses) ? tracker.courses : [],
      calendar_events: Array.isArray(tracker.calendar_events) ? tracker.calendar_events : [],
      updatedAt: tracker.last_updated || now,
    },
    [SYNC_KEYS.ASSIGNMENTS]: {
      assignments: Array.isArray(tracker.assignments) ? tracker.assignments : [],
      ignored_assignment_ids: Array.isArray(tracker.ignored_assignment_ids) ? tracker.ignored_assignment_ids : [],
      ignored_assignment_keys: Array.isArray(tracker.ignored_assignment_keys) ? tracker.ignored_assignment_keys : [],
      updatedAt: now,
    },
    [SYNC_KEYS.EXAMS]: {
      exams: Array.isArray(tracker.exams) ? tracker.exams : [],
      deletedIds: Array.isArray(tracker._deleted_exam_ids) ? tracker._deleted_exam_ids : [],
      updatedAt: now,
    },
    [SYNC_KEYS.DELIVERABLES]: {
      deliverables: Array.isArray(tracker.deliverables) ? tracker.deliverables : [],
      deletedIds: Array.isArray(tracker._deleted_deliverable_ids) ? tracker._deleted_deliverable_ids : [],
      ignoredPaths: Array.isArray(tracker._ignored_deliverable_paths) ? tracker._ignored_deliverable_paths : [],
      vaultSubjects: Array.isArray(tracker.vault_subjects) ? tracker.vault_subjects : [],
      deletedSubjectIds: Array.isArray(tracker._deleted_vault_subject_ids) ? tracker._deleted_vault_subject_ids : [],
      updatedAt: now,
    },
    [SYNC_KEYS.EECLASS]: {
      last_updated: tracker.last_updated || now,
      announcements: Array.isArray(tracker.announcements) ? tracker.announcements : [],
      eeclass_dashboard: tracker.eeclass_dashboard || { recent_events: [], latest_announcements: [] },
    },
  };
}

function parseTimeMs(val) {
  if (!val) return 0;
  const ms = Date.parse(val);
  return Number.isFinite(ms) ? ms : 0;
}

export function mergeAssignmentsBucket(localBucket = {}, remoteBucket = {}) {
  const ignoredIds = new Set([
    ...(localBucket.ignored_assignment_ids || []),
    ...(remoteBucket.ignored_assignment_ids || []),
  ]);
  const ignoredKeys = new Set([
    ...(localBucket.ignored_assignment_keys || []),
    ...(remoteBucket.ignored_assignment_keys || []),
  ]);

  const byId = new Map();
  const ingest = (list, preferRemote) => {
    for (const item of list || []) {
      if (!item?.id) continue;
      const key = `${item.course}_${item.title}`;
      if (ignoredIds.has(item.id) || ignoredKeys.has(key)) continue;

      const existing = byId.get(item.id);
      if (!existing) {
        byId.set(item.id, item);
      } else {
        const tNew = parseTimeMs(item.updatedAt);
        const tOld = parseTimeMs(existing.updatedAt);
        if (tNew > tOld) {
          byId.set(item.id, item);
        } else if (tNew === tOld) {
          // If one side marked completed while timestamps are absent, respect remote when preferRemote
          if (preferRemote && item.status !== existing.status) {
            byId.set(item.id, item);
          } else {
            byId.set(item.id, { ...existing, ...item });
          }
        }
      }
    }
  };

  ingest(localBucket.assignments, false);
  ingest(remoteBucket.assignments, true);

  return {
    assignments: Array.from(byId.values()),
    ignored_assignment_ids: Array.from(ignoredIds),
    ignored_assignment_keys: Array.from(ignoredKeys),
    updatedAt: new Date().toISOString(),
  };
}

export function mergeDeliverablesBucket(localBucket = {}, remoteBucket = {}) {
  const deletedIds = new Set([
    ...(localBucket.deletedIds || []),
    ...(remoteBucket.deletedIds || []),
  ]);
  const ignoredPaths = new Set([
    ...(localBucket.ignoredPaths || []).map(normalizeAssetPath),
    ...(remoteBucket.ignoredPaths || []).map(normalizeAssetPath),
  ].filter(Boolean));

  const byPath = new Map();
  const ingest = (list) => {
    for (const item of list || []) {
      if (!item) continue;
      if (item.id && deletedIds.has(item.id)) continue;
      const normPath = normalizeAssetPath(item.path || item.id);
      if (!normPath) continue;
      const existing = byPath.get(normPath);
      if (!existing) {
        byPath.set(normPath, { ...item, path: item.path ? normalizeAssetPath(item.path) : item.path });
      } else {
        const tNew = parseTimeMs(item.updatedAt);
        const tOld = parseTimeMs(existing.updatedAt);
        if (tNew >= tOld) {
          byPath.set(normPath, { ...existing, ...item, path: normalizeAssetPath(item.path || existing.path) });
        }
      }
    }
  };

  ingest(localBucket.deliverables);
  ingest(remoteBucket.deliverables);

  const mergedSubjects = mergeKeyedItems(
    localBucket.vaultSubjects || [],
    localBucket.deletedSubjectIds || [],
    remoteBucket.vaultSubjects || [],
    remoteBucket.deletedSubjectIds || []
  );

  return {
    deliverables: Array.from(byPath.values()),
    deletedIds: Array.from(deletedIds).slice(-200),
    ignoredPaths: Array.from(ignoredPaths).slice(-300),
    vaultSubjects: mergedSubjects.items,
    deletedSubjectIds: mergedSubjects.deletedIds,
    updatedAt: new Date().toISOString(),
  };
}

export function mergeKeyedItems(localItems = [], localDeleted = [], remoteItems = [], remoteDeleted = []) {
  const deleted = new Set([...(localDeleted || []), ...(remoteDeleted || [])]);
  const map = new Map();

  for (const item of localItems || []) {
    if (!item?.id || deleted.has(item.id)) continue;
    map.set(item.id, item);
  }
  for (const item of remoteItems || []) {
    if (!item?.id || deleted.has(item.id)) continue;
    const prev = map.get(item.id);
    if (!prev) {
      map.set(item.id, item);
    } else {
      const tRemote = parseTimeMs(item.updatedAt);
      const tLocal = parseTimeMs(prev.updatedAt);
      if (tRemote >= tLocal) {
        map.set(item.id, item);
      }
    }
  }

  return {
    items: Array.from(map.values()),
    deletedIds: Array.from(deleted).slice(-200),
  };
}

export function mergeStudyLogs(localLog = {}, remoteLog = {}) {
  const merged = {};
  const keys = new Set([...Object.keys(localLog || {}), ...Object.keys(remoteLog || {})]);
  for (const k of keys) {
    const lv = Number(localLog?.[k]) || 0;
    const rv = Number(remoteLog?.[k]) || 0;
    merged[k] = Math.max(lv, rv);
  }
  return merged;
}

export function mergeNukeStats(localStats = null, remoteStats = null) {
  const local = localStats && typeof localStats === 'object' ? localStats : {};
  const remote = remoteStats && typeof remoteStats === 'object' ? remoteStats : {};

  const dailyCounts = mergeStudyLogs(local.dailyCounts || {}, remote.dailyCounts || {});
  const dailyDetails = {};
  const detailDates = new Set([
    ...Object.keys(local.dailyDetails || {}),
    ...Object.keys(remote.dailyDetails || {}),
  ]);
  for (const date of detailDates) {
    const seen = new Set();
    const mergedList = [];
    for (const item of [...(local.dailyDetails?.[date] || []), ...(remote.dailyDetails?.[date] || [])]) {
      if (!item || typeof item !== 'object') continue;
      const sig = `${item.time || ''}_${item.totalNukes || ''}_${item.vehicle || ''}`;
      if (seen.has(sig)) continue;
      seen.add(sig);
      mergedList.push(item);
    }
    mergedList.sort((a, b) => String(a.time || '').localeCompare(String(b.time || '')));
    if (mergedList.length > 0) dailyDetails[date] = mergedList;
  }

  const totalNukes = Math.max(Number(local.totalNukes) || 0, Number(remote.totalNukes) || 0);
  const lastNukeTimestamp = [local.lastNukeTimestamp, remote.lastNukeTimestamp]
    .filter(Boolean)
    .sort()
    .pop() || null;
  const dayKey = [local.dayKey, remote.dayKey].filter(Boolean).sort().pop() || null;
  const now = new Date();
  const todayKey = `${now.getFullYear()}-${String(now.getMonth() + 1).padStart(2, '0')}-${String(now.getDate()).padStart(2, '0')}`;
  const todayNukes = Number(dailyCounts[todayKey]) || 0;
  const recordCount = Object.values(dailyCounts).reduce((sum, n) => sum + (Number(n) || 0), 0);

  return {
    available: Boolean(local.available || remote.available || recordCount > 0 || totalNukes > 0),
    dir: local.dir || remote.dir || '',
    dailyCounts,
    dailyDetails,
    totalNukes,
    todayNukes,
    dayKey,
    lastNukeTimestamp,
    recordCount,
    updatedAt: [local.updatedAt, remote.updatedAt].filter(Boolean).sort().pop() || new Date().toISOString(),
  };
}

export function mergeRemindersPayload(localPayload = {}, remotePayload = {}) {
  const tLocal = parseTimeMs(localPayload.updatedAt);
  const tRemote = parseTimeMs(remotePayload.updatedAt);

  const reminders = tRemote >= tLocal && Array.isArray(remotePayload.reminders) && remotePayload.reminders.length > 0
    ? remotePayload.reminders
    : (Array.isArray(localPayload.reminders) ? localPayload.reminders : (remotePayload.reminders || []));

  const completions = {
    ...(localPayload.completions || {}),
    ...(remotePayload.completions || {}),
  };

  return {
    reminders,
    completions,
    updatedAt: new Date(Math.max(tLocal, tRemote, Date.now())).toISOString(),
  };
}

export function mergeReadingPositionsPayload(localPayload = {}, remotePayload = {}, maxEntries = 400) {
  const localMap = localPayload?.positions && typeof localPayload.positions === 'object' ? localPayload.positions : {};
  const remoteMap = remotePayload?.positions && typeof remotePayload.positions === 'object' ? remotePayload.positions : {};

  const mergedEntries = new Map();
  let localHasNewer = false;

  const ingest = (sourceMap, isRemote) => {
    for (const [rawKey, entry] of Object.entries(sourceMap)) {
      const normKey = normalizeAssetPath(rawKey);
      if (!normKey || !entry || typeof entry !== 'object') continue;
      const existing = mergedEntries.get(normKey);
      if (!existing) {
        mergedEntries.set(normKey, entry);
        if (!isRemote && !(normKey in remoteMap) && !(rawKey in remoteMap)) {
          localHasNewer = true;
        }
      } else {
        const tNew = parseTimeMs(entry.updatedAt);
        const tOld = parseTimeMs(existing.updatedAt);
        if (isRemote) {
          if (tNew >= tOld) {
            mergedEntries.set(normKey, entry);
          } else {
            localHasNewer = true;
          }
        } else if (tNew > tOld) {
          mergedEntries.set(normKey, entry);
          localHasNewer = true;
        }
      }
    }
  };

  ingest(localMap, false);
  ingest(remoteMap, true);

  const sorted = Array.from(mergedEntries.entries())
    .sort((a, b) => parseTimeMs(b[1]?.updatedAt) - parseTimeMs(a[1]?.updatedAt))
    .slice(0, maxEntries);

  const positions = {};
  let latestMs = Math.max(parseTimeMs(localPayload?.updatedAt), parseTimeMs(remotePayload?.updatedAt));
  for (const [k, v] of sorted) {
    positions[k] = v;
    const ms = parseTimeMs(v?.updatedAt);
    if (ms > latestMs) latestMs = ms;
  }

  return {
    positions,
    updatedAt: latestMs > 0 ? new Date(latestMs).toISOString() : new Date().toISOString(),
    localHasNewer,
  };
}

export function isReservedStorageKey(key) {
  return /^(tc_|sb-|wt_|supabase\.|__tc_)/i.test(String(key || ''));
}

export function sanitizeHtmlEntries(rawEntries = {}) {
  const clean = {};
  if (!rawEntries || typeof rawEntries !== 'object' || Array.isArray(rawEntries)) {
    return clean;
  }
  for (const [k, v] of Object.entries(rawEntries)) {
    if (!k || isReservedStorageKey(k)) continue;
    if (typeof v !== 'string') continue;
    clean[k] = v;
  }
  return clean;
}

export function mergeHtmlStatesPayload(localPayload = {}, remotePayload = {}, maxFiles = 200) {
  const localMap = localPayload?.states && typeof localPayload.states === 'object' ? localPayload.states : {};
  const remoteMap = remotePayload?.states && typeof remotePayload.states === 'object' ? remotePayload.states : {};

  const remoteNormKeys = new Set(
    Object.keys(remoteMap).map((k) => normalizeAssetPath(k)).filter(Boolean)
  );
  const mergedEntries = new Map();
  let localHasNewer = false;

  const normalizeRecord = (rec) => {
    if (!rec || typeof rec !== 'object') return null;
    const entries = sanitizeHtmlEntries(rec.entries);
    const updatedAt = rec.updatedAt && parseTimeMs(rec.updatedAt) > 0
      ? new Date(parseTimeMs(rec.updatedAt)).toISOString()
      : '';
    return { entries, updatedAt };
  };

  const ingest = (sourceMap, isRemote) => {
    for (const [rawKey, rawRec] of Object.entries(sourceMap)) {
      const normKey = normalizeAssetPath(rawKey);
      if (!normKey) continue;
      const rec = normalizeRecord(rawRec);
      if (!rec) continue;
      const existing = mergedEntries.get(normKey);
      if (!existing) {
        mergedEntries.set(normKey, rec);
        if (!isRemote && !remoteNormKeys.has(normKey)) {
          localHasNewer = true;
        }
      } else {
        const tNew = parseTimeMs(rec.updatedAt);
        const tOld = parseTimeMs(existing.updatedAt);
        if (isRemote) {
          if (tNew >= tOld) {
            mergedEntries.set(normKey, rec);
          } else {
            localHasNewer = true;
          }
        } else if (tNew > tOld) {
          mergedEntries.set(normKey, rec);
          localHasNewer = true;
        }
      }
    }
  };

  ingest(localMap, false);
  ingest(remoteMap, true);

  const sorted = Array.from(mergedEntries.entries())
    .sort((a, b) => parseTimeMs(b[1]?.updatedAt) - parseTimeMs(a[1]?.updatedAt))
    .slice(0, maxFiles);

  const states = {};
  let latestMs = Math.max(parseTimeMs(localPayload?.updatedAt), parseTimeMs(remotePayload?.updatedAt));
  for (const [k, v] of sorted) {
    states[k] = v;
    const ms = parseTimeMs(v?.updatedAt);
    if (ms > latestMs) latestMs = ms;
  }

  return {
    states,
    updatedAt: latestMs > 0 ? new Date(latestMs).toISOString() : new Date().toISOString(),
    localHasNewer,
  };
}

export function assembleTrackerFromBuckets(baseTracker = {}, remoteDocs = {}, isElectronLocalFirst = false) {
  const localBuckets = splitTrackerToBuckets(baseTracker);
  const next = { ...baseTracker };

  // 1. Courses & calendar
  const rCourses = remoteDocs[SYNC_KEYS.COURSES];
  if (rCourses && Array.isArray(rCourses.courses) && rCourses.courses.length > 0) {
    if (!isElectronLocalFirst || parseTimeMs(rCourses.updatedAt) >= parseTimeMs(localBuckets[SYNC_KEYS.COURSES].updatedAt)) {
      next.academic_year = rCourses.academic_year || next.academic_year;
      if (rCourses.current_semester) next.current_semester = rCourses.current_semester;
      if (Array.isArray(rCourses.semesters)) next.semesters = rCourses.semesters;
      next.courses = rCourses.courses;
      if (Array.isArray(rCourses.calendar_events) && rCourses.calendar_events.length > 0) {
        next.calendar_events = rCourses.calendar_events;
      }
    }
  }

  // 2. Assignments
  const rAssign = remoteDocs[SYNC_KEYS.ASSIGNMENTS];
  if (rAssign) {
    const mergedAssign = isElectronLocalFirst
      ? mergeAssignmentsBucket(localBuckets[SYNC_KEYS.ASSIGNMENTS], rAssign)
      : {
          assignments: Array.isArray(rAssign.assignments) ? rAssign.assignments : (next.assignments || []),
          ignored_assignment_ids: rAssign.ignored_assignment_ids || [],
          ignored_assignment_keys: rAssign.ignored_assignment_keys || [],
        };
    next.assignments = mergedAssign.assignments;
    next.ignored_assignment_ids = mergedAssign.ignored_assignment_ids;
    next.ignored_assignment_keys = mergedAssign.ignored_assignment_keys;
  }

  // 3. Exams
  const rExams = remoteDocs[SYNC_KEYS.EXAMS];
  if (rExams) {
    if (isElectronLocalFirst) {
      const merged = mergeKeyedItems(
        localBuckets[SYNC_KEYS.EXAMS].exams,
        localBuckets[SYNC_KEYS.EXAMS].deletedIds,
        rExams.exams || [],
        rExams.deletedIds || []
      );
      next.exams = merged.items;
      next._deleted_exam_ids = merged.deletedIds;
    } else if (Array.isArray(rExams.exams)) {
      next.exams = rExams.exams;
      next._deleted_exam_ids = rExams.deletedIds || [];
    }
  }

  // 4. Deliverables & Vault-only Subjects
  const rDel = remoteDocs[SYNC_KEYS.DELIVERABLES];
  if (rDel) {
    const mergedDel = isElectronLocalFirst
      ? mergeDeliverablesBucket(localBuckets[SYNC_KEYS.DELIVERABLES], rDel)
      : {
          deliverables: Array.isArray(rDel.deliverables) ? rDel.deliverables : (next.deliverables || []),
          deletedIds: rDel.deletedIds || [],
          ignoredPaths: rDel.ignoredPaths || [],
          vaultSubjects: Array.isArray(rDel.vaultSubjects) ? rDel.vaultSubjects : (next.vault_subjects || []),
          deletedSubjectIds: rDel.deletedSubjectIds || [],
        };
    next.deliverables = mergedDel.deliverables;
    next._deleted_deliverable_ids = mergedDel.deletedIds;
    next._ignored_deliverable_paths = mergedDel.ignoredPaths;
    next.vault_subjects = mergedDel.vaultSubjects;
    next._deleted_vault_subject_ids = mergedDel.deletedSubjectIds;
  }

  // 5. EEClass dashboard & announcements
  const rEeclass = remoteDocs[SYNC_KEYS.EECLASS];
  if (rEeclass) {
    const tRemote = parseTimeMs(rEeclass.last_updated);
    const tLocal = parseTimeMs(baseTracker.last_updated);
    if (!isElectronLocalFirst || tRemote >= tLocal) {
      if (rEeclass.last_updated) next.last_updated = rEeclass.last_updated;
      if (Array.isArray(rEeclass.announcements)) next.announcements = rEeclass.announcements;
      if (rEeclass.eeclass_dashboard) next.eeclass_dashboard = rEeclass.eeclass_dashboard;
    }
  }

  return next;
}

// ============================================================================
// Remote Pull / Push / Broadcast Fast-Lane / Realtime
// ============================================================================

function getUtf8ByteLength(str) {
  if (typeof TextEncoder !== 'undefined') {
    return new TextEncoder().encode(str).length;
  }
  return str.length * 2;
}

function emitBroadcastUpdate(key, payload, rowMeta = null) {
  if (!realtimeChannel || !realtimeSubscribedOnce) return;
  const updatedBy = getDeviceId();
  const version = rowMeta?.version !== undefined ? Number(rowMeta.version) : undefined;
  const updated_at = rowMeta?.updated_at || new Date().toISOString();

  let messagePayload = {
    key,
    version,
    updated_at,
    updated_by: updatedBy,
  };

  try {
    const serialized = JSON.stringify(payload);
    if (getUtf8ByteLength(serialized) <= BROADCAST_INLINE_MAX_BYTES) {
      messagePayload.payload = payload;
    } else {
      messagePayload.signalOnly = true;
    }
  } catch {
    messagePayload.signalOnly = true;
  }

  realtimeChannel.send({
    type: 'broadcast',
    event: BROADCAST_EVENT,
    payload: messagePayload,
  }).catch(() => {});
}

async function resolveAuthFast() {
  const cached = getCachedCloudAuthState();
  if (cached?.hydrated) return cached;
  return getCloudAuthState();
}

export async function pullSingleCloudDoc(key) {
  const cfg = getResolvedCloudConfig();
  if (!cfg.configured || !key) return { success: false, doc: null };
  const client = getSupabaseClient();
  if (!client) return { success: false, doc: null };

  try {
    const { data, error } = await client
      .from('tc_sync_docs')
      .select('key, payload, version, updated_at, updated_by')
      .eq('key', key)
      .maybeSingle();
    if (error || !data) return { success: false, error: error?.message, doc: null };

    markDocSynced(data.key, data.payload, {
      version: data.version,
      updated_at: data.updated_at,
    });
    if (data.key === SYNC_KEYS.ASSET_MANIFEST) {
      setAssetManifest(data.payload);
    }
    emitStatus({ lastSyncedAt: new Date().toISOString() });
    return { success: true, doc: data.payload, row: data };
  } catch (err) {
    return { success: false, error: err?.message, doc: null };
  }
}

export async function pullChangedCloudDocs({ force = false, silent = false } = {}) {
  const cfg = getResolvedCloudConfig();
  if (!cfg.configured) {
    emitStatus({ status: 'unconfigured', configured: false, canWrite: false, error: null });
    return { success: false, unconfigured: true, docs: getCachedCloudDocs(), changedKeys: [], remoteKeys: [] };
  }

  const client = getSupabaseClient();
  const auth = await resolveAuthFast();
  if (!silent) {
    emitStatus({ status: 'syncing', configured: true, canWrite: auth.canWrite, error: null });
  }

  try {
    const cachedDocs = getCachedCloudDocs();
    const cachedVersions = readLocalVersions();
    const hasLocalCache = Object.keys(cachedDocs).length > 0 && Object.keys(cachedVersions).length > 0;

    let fetchedRows = [];
    let remoteKeys = [];

    if (!force && hasLocalCache) {
      // Phase 1: ultra-lightweight version index fetch (~1 KB)
      const { data: metaRows, error: metaErr } = await client
        .from('tc_sync_docs')
        .select('key, version, updated_at, updated_by');

      if (metaErr) {
        emitStatus({
          status: typeof navigator !== 'undefined' && !navigator.onLine ? 'offline' : 'error',
          error: metaErr.message,
        });
        return { success: false, error: metaErr.message, docs: cachedDocs, changedKeys: [], remoteKeys: [] };
      }

      const staleKeys = [];
      for (const meta of metaRows || []) {
        remoteKeys.push(meta.key);
        const localVer = cachedVersions[meta.key];
        const versionChanged = !localVer
          || Number(meta.version) !== Number(localVer.version)
          || (meta.updated_at && meta.updated_at !== localVer.updated_at)
          || !(meta.key in cachedDocs);
        if (versionChanged) {
          staleKeys.push(meta.key);
        }
      }

      if (staleKeys.length > 0) {
        // Phase 2: fetch ONLY changed payloads
        const { data: diffRows, error: diffErr } = await client
          .from('tc_sync_docs')
          .select('key, payload, version, updated_at, updated_by')
          .in('key', staleKeys);

        if (diffErr) {
          emitStatus({
            status: typeof navigator !== 'undefined' && !navigator.onLine ? 'offline' : 'error',
            error: diffErr.message,
          });
          return { success: false, error: diffErr.message, docs: cachedDocs, changedKeys: [], remoteKeys };
        }
        fetchedRows = diffRows || [];
      }
    } else {
      const { data, error } = await client
        .from('tc_sync_docs')
        .select('key, payload, version, updated_at, updated_by');

      if (error) {
        emitStatus({
          status: typeof navigator !== 'undefined' && !navigator.onLine ? 'offline' : 'error',
          error: error.message,
        });
        return { success: false, error: error.message, docs: cachedDocs, changedKeys: [], remoteKeys: [] };
      }
      fetchedRows = data || [];
      remoteKeys = fetchedRows.map((r) => r.key);
    }

    const changedDocs = {};
    const changedKeys = [];
    for (const row of fetchedRows) {
      changedDocs[row.key] = row.payload;
      changedKeys.push(row.key);
      markDocSynced(row.key, row.payload, {
        version: row.version,
        updated_at: row.updated_at,
      });
      if (row.key === SYNC_KEYS.ASSET_MANIFEST) {
        setAssetManifest(row.payload);
      }
    }
    flushLocalCacheToStorage();

    emitStatus({
      status: auth.canWrite ? 'synced' : 'readonly',
      lastSyncedAt: new Date().toISOString(),
      canWrite: auth.canWrite,
      configured: true,
      error: null,
    });

    return {
      success: true,
      docs: changedDocs,
      allDocs: getCachedCloudDocs(),
      changedKeys,
      remoteKeys,
      canWrite: auth.canWrite,
    };
  } catch (err) {
    emitStatus({
      status: typeof navigator !== 'undefined' && !navigator.onLine ? 'offline' : 'error',
      error: err?.message || '雲端拉取失敗',
    });
    return { success: false, error: err?.message, docs: getCachedCloudDocs(), changedKeys: [], remoteKeys: [] };
  }
}

export async function pullAllCloudDocs() {
  const res = await pullChangedCloudDocs({ force: true });
  return { ...res, docs: res.allDocs || res.docs };
}

async function performBatchUpsert(entries) {
  const validEntries = (entries || []).filter(([key, payload]) => Boolean(key) && payload !== undefined);
  if (validEntries.length === 0) return { success: true, results: [] };

  const client = getSupabaseClient();
  if (!client) return { success: false, unconfigured: true, results: [] };

  if (typeof navigator !== 'undefined' && !navigator.onLine) {
    const pending = readPendingWrites();
    const nowIso = new Date().toISOString();
    for (const [key, payload] of validEntries) {
      pending[key] = { payload, queuedAt: nowIso };
    }
    savePendingWrites(pending);
    emitStatus({ status: 'offline' });
    return { success: false, offline: true, results: [] };
  }

  const auth = await resolveAuthFast();
  const deviceId = getDeviceId();
  const rows = validEntries.map(([key, payload]) => ({
    key,
    payload,
    updated_by: deviceId,
  }));

  if (auth.canWrite) {
    emitStatus({ status: 'syncing', canWrite: true });
  }

  const { data: savedMeta, error } = await client
    .from('tc_sync_docs')
    .upsert(rows, { onConflict: 'key' })
    .select('key, version, updated_at');

  if (error) {
    const isRls = /row-level security|permission|42501|unauthorized/i.test(error.message || '');
    const pending = readPendingWrites();
    const nowIso = new Date().toISOString();
    for (const [key, payload] of validEntries) {
      pending[key] = { payload, queuedAt: nowIso };
    }
    savePendingWrites(pending);
    if (isRls) {
      emitStatus({ status: 'readonly', canWrite: false, error: null });
      return { success: false, authRequired: true, results: validEntries.map(([key]) => ({ key, authRequired: true })) };
    }
    emitStatus({ status: 'error', error: error.message });
    return { success: false, error: error.message, results: validEntries.map(([key]) => ({ key, error: error.message })) };
  }

  const metaByKey = new Map((savedMeta || []).map((r) => [r.key, r]));
  const pending = readPendingWrites();
  let pendingDirty = false;

  for (const [key, payload] of validEntries) {
    const meta = metaByKey.get(key) || null;
    markDocSynced(key, payload, meta);
    if (pending[key]) {
      delete pending[key];
      pendingDirty = true;
    }
    emitBroadcastUpdate(key, payload, meta);
  }
  if (pendingDirty) {
    savePendingWrites(pending);
  }
  flushLocalCacheToStorage();

  emitStatus({
    status: 'synced',
    lastSyncedAt: new Date().toISOString(),
    error: null,
    canWrite: auth.canWrite,
  });

  return {
    success: true,
    results: validEntries.map(([key]) => ({ key, success: true })),
  };
}

async function performUpsert(key, payload) {
  const res = await performBatchUpsert([[key, payload]]);
  if (res.success) return { success: true };
  return {
    success: false,
    unconfigured: res.unconfigured,
    offline: res.offline,
    authRequired: res.authRequired,
    error: res.error,
  };
}

export function pushCloudDoc(key, payload, { immediate = false, delayMs = 150, skipIfUnchanged = false } = {}) {
  if (skipIfUnchanged && !hasLocalChangeSinceSync(key, payload)) {
    return Promise.resolve({ success: true, skipped: true });
  }
  writeLocalCache(key, payload);
  const cfg = getResolvedCloudConfig();
  if (!cfg.configured) return Promise.resolve({ success: false, unconfigured: true });

  if (debounceTimers.has(key)) {
    clearTimeout(debounceTimers.get(key));
    debounceTimers.delete(key);
  }

  if (immediate) {
    pendingDebouncedPayloads.delete(key);
    return performUpsert(key, payload);
  }

  pendingDebouncedPayloads.set(key, payload);
  return new Promise((resolve) => {
    const timer = setTimeout(async () => {
      debounceTimers.delete(key);
      const latestPayload = pendingDebouncedPayloads.get(key);
      pendingDebouncedPayloads.delete(key);
      const res = await performUpsert(key, latestPayload !== undefined ? latestPayload : payload);
      resolve(res);
    }, delayMs);
    debounceTimers.set(key, timer);
  });
}

export async function pushCloudDocsBatch(docMap = {}, { immediate = true, onlyChanged = true } = {}) {
  const entries = Object.entries(docMap || {}).filter(([k, v]) => {
    if (!k || v === undefined) return false;
    if (onlyChanged && !hasLocalChangeSinceSync(k, v)) return false;
    return true;
  });
  if (entries.length === 0) return { success: true, skipped: true, results: [] };

  for (const [k, v] of entries) {
    writeLocalCache(k, v);
    if (debounceTimers.has(k)) {
      clearTimeout(debounceTimers.get(k));
      debounceTimers.delete(k);
    }
    pendingDebouncedPayloads.delete(k);
  }

  const cfg = getResolvedCloudConfig();
  if (!cfg.configured) return { success: false, unconfigured: true, results: [] };

  if (!immediate) {
    const results = await Promise.all(entries.map(([k, v]) => pushCloudDoc(k, v, { immediate: false })));
    return {
      success: results.every((r) => r?.success),
      authRequired: results.some((r) => r?.authRequired),
      results,
    };
  }

  return performBatchUpsert(entries);
}

export async function pushTrackerBuckets(tracker, { immediate = false, onlyChanged = true } = {}) {
  const buckets = splitTrackerToBuckets(tracker);
  return pushCloudDocsBatch(buckets, { immediate, onlyChanged });
}

export async function flushPendingWrites() {
  const combined = new Map();

  // First harvest any active debounced writes (critical on mobile backgrounding / app close!)
  if (pendingDebouncedPayloads.size > 0) {
    for (const timer of debounceTimers.values()) {
      clearTimeout(timer);
    }
    debounceTimers.clear();
    for (const [key, payload] of pendingDebouncedPayloads.entries()) {
      combined.set(key, payload);
    }
    pendingDebouncedPayloads.clear();
  }

  const pending = readPendingWrites();
  for (const [key, item] of Object.entries(pending)) {
    if (!combined.has(key) && item?.payload !== undefined) {
      combined.set(key, item.payload);
    }
  }

  if (combined.size === 0) {
    flushLocalCacheToStorage();
    return { flushed: 0, remaining: 0 };
  }

  const entries = Array.from(combined.entries());
  const res = await performBatchUpsert(entries);
  const remaining = Object.keys(readPendingWrites()).length;
  return {
    flushed: res.success ? entries.length : 0,
    remaining,
    authRequired: res.authRequired,
  };
}

export function subscribeCloudRealtime(onDocChanged, { onReconnect } = {}) {
  const client = getSupabaseClient();
  if (!client) return () => {};

  if (realtimeChannel) {
    try { client.removeChannel(realtimeChannel); } catch {}
    realtimeChannel = null;
  }
  realtimeSubscribedOnce = false;
  hasRealtimeSubscribed = false;

  const myDeviceId = getDeviceId();

  const applyIncoming = (key, payload, rowMeta = null) => {
    if (!key || !payload) return;
    const versions = readLocalVersions();
    const localVer = versions[key];
    if (
      rowMeta?.version !== undefined
      && localVer?.version !== undefined
      && Number(rowMeta.version) <= Number(localVer.version)
    ) {
      return; // Already applied this exact or newer version (dedup Broadcast vs postgres_changes)
    }

    markDocSynced(key, payload, {
      version: rowMeta?.version,
      updated_at: rowMeta?.updated_at,
    });
    if (key === SYNC_KEYS.ASSET_MANIFEST) {
      setAssetManifest(payload);
    }
    emitStatus({ lastSyncedAt: new Date().toISOString() });
    try {
      onDocChanged?.(key, payload, rowMeta);
    } catch (err) {
      console.error('Realtime handler error:', err);
    }
  };

  realtimeChannel = client
    .channel('tc-sync-docs-live', {
      config: {
        broadcast: { self: false, ack: false },
      },
    })
    .on(
      'broadcast',
      { event: BROADCAST_EVENT },
      async (msg) => {
        const data = msg?.payload;
        if (!data?.key || data.updated_by === myDeviceId) return;
        if (data.payload && !data.signalOnly) {
          applyIncoming(data.key, data.payload, {
            version: data.version,
            updated_at: data.updated_at,
            updated_by: data.updated_by,
          });
          return;
        }
        // Oversized doc signal -> immediately fetch only that doc
        const pulled = await pullSingleCloudDoc(data.key);
        if (pulled.success && pulled.doc) {
          emitStatus({ lastSyncedAt: new Date().toISOString() });
          try {
            onDocChanged?.(data.key, pulled.doc, pulled.row);
          } catch (err) {
            console.error('Broadcast pull handler error:', err);
          }
        }
      }
    )
    .on(
      'postgres_changes',
      { event: '*', schema: 'public', table: 'tc_sync_docs' },
      (change) => {
        const row = change.new;
        if (!row?.key || !row?.payload) return;
        if (row.updated_by === myDeviceId) return;
        applyIncoming(row.key, row.payload, row);
      }
    )
    .subscribe((status) => {
      if (status === 'SUBSCRIBED') {
        realtimeSubscribedOnce = true;
        if (hasRealtimeSubscribed) {
          // Reconnected after sleep/network drop -> immediately catch up missed changes
          try { onReconnect?.(); } catch {}
        } else {
          hasRealtimeSubscribed = true;
        }
      }
    });

  const onOnline = () => {
    flushPendingWrites();
    try { onReconnect?.(); } catch {}
  };
  const onFlushBeforeHide = () => {
    flushPendingWrites();
  };
  const onVisibilityChange = () => {
    if (document.visibilityState === 'hidden') {
      flushPendingWrites();
    }
  };

  if (typeof window !== 'undefined') {
    window.addEventListener('online', onOnline);
    window.addEventListener('pagehide', onFlushBeforeHide);
    window.addEventListener('beforeunload', onFlushBeforeHide);
  }
  if (typeof document !== 'undefined') {
    document.addEventListener('visibilitychange', onVisibilityChange);
  }

  return () => {
    if (typeof window !== 'undefined') {
      window.removeEventListener('online', onOnline);
      window.removeEventListener('pagehide', onFlushBeforeHide);
      window.removeEventListener('beforeunload', onFlushBeforeHide);
    }
    if (typeof document !== 'undefined') {
      document.removeEventListener('visibilitychange', onVisibilityChange);
    }
    flushLocalCacheToStorage();
    if (realtimeChannel) {
      try { client.removeChannel(realtimeChannel); } catch {}
      realtimeChannel = null;
      realtimeSubscribedOnce = false;
      hasRealtimeSubscribed = false;
    }
  };
}

