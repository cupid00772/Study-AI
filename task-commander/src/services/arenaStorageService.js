// ============================================================================
// Task Commander — Exam Arena Hybrid Persistence & Cross-Platform Sync Service
// Coordinates:
//   1. localStorage instant cache (with legacy v1 migration)
//   2. Electron local disk (Test_Bank/Exam_paper/Transfer/exam_arena_history.json)
//   3. Supabase Realtime doc (SYNC_KEYS.ARENA_STATE) for history, mistakes,
//      unfinished taking drafts, and pending self-grade review drafts
// ============================================================================

import {
  ARENA_PATHS,
  createEmptyArenaState,
  normalizeArenaStatePayload,
  mergeArenaStatePayload,
} from '../utils/examArenaUtils';
import {
  SYNC_KEYS,
  getCachedCloudDocs,
  pushCloudDoc,
} from './cloudSyncService';
import {
  getAssetManifestEntry,
  fetchCloudAssetText,
} from './cloudAssetService';

export const LOCAL_HISTORY_KEY = 'tc_exam_arena_history_v1';
export const LOCAL_MISTAKES_KEY = 'tc_exam_arena_mistakes_v1';
export const LOCAL_DRAFTS_KEY = 'tc_exam_arena_drafts_v1';
export const LOCAL_LEGACY_REVIEW_DRAFT_KEY = 'tc_exam_arena_review_draft_v1';
export const LOCAL_REVIEW_DRAFTS_KEY = 'tc_exam_arena_review_drafts_v2';
export const LOCAL_ARENA_META_KEY = 'tc_exam_arena_meta_v2';

function readJson(key, fallback) {
  try {
    const raw = localStorage.getItem(key);
    return raw ? JSON.parse(raw) : fallback;
  } catch {
    return fallback;
  }
}

function writeJson(key, value) {
  try {
    localStorage.setItem(key, JSON.stringify(value));
    return true;
  } catch {
    return false;
  }
}

export function readLocalArenaState() {
  const history = readJson(LOCAL_HISTORY_KEY, []);
  const mistakes = readJson(LOCAL_MISTAKES_KEY, []);
  const drafts = readJson(LOCAL_DRAFTS_KEY, {});
  const reviewDrafts = readJson(LOCAL_REVIEW_DRAFTS_KEY, {});
  const legacyReviewDraft = readJson(LOCAL_LEGACY_REVIEW_DRAFT_KEY, null);
  const meta = readJson(LOCAL_ARENA_META_KEY, {});

  return normalizeArenaStatePayload({
    history: Array.isArray(history) ? history : [],
    mistakes: Array.isArray(mistakes) ? mistakes : [],
    drafts: drafts && typeof drafts === 'object' ? drafts : {},
    reviewDrafts: reviewDrafts && typeof reviewDrafts === 'object' ? reviewDrafts : {},
    legacyReviewDraft,
    deletedDrafts: meta?.deletedDrafts || {},
    deletedReviewDrafts: meta?.deletedReviewDrafts || {},
    updatedAt: meta?.updatedAt || null,
  });
}

export function writeLocalArenaState(state) {
  const normalized = normalizeArenaStatePayload(state);
  let okH = writeJson(LOCAL_HISTORY_KEY, normalized.history);
  if (!okH) {
    // Quota fallback: keep full examSnapshot on the newest 15 attempts, slim older ones
    // (responses + questionSummaries are still preserved for every entry, and disk/cloud keep full snapshots)
    const slimmedHistory = (normalized.history || []).map((h, idx) =>
      idx >= 15 && h?.examSnapshot ? { ...h, examSnapshot: null } : h
    );
    okH = writeJson(LOCAL_HISTORY_KEY, slimmedHistory);
    if (!okH) {
      const bareHistory = (normalized.history || []).map((h) =>
        h?.examSnapshot ? { ...h, examSnapshot: null } : h
      );
      okH = writeJson(LOCAL_HISTORY_KEY, bareHistory);
    }
  }
  const okM = writeJson(LOCAL_MISTAKES_KEY, normalized.mistakes);
  const okD = writeJson(LOCAL_DRAFTS_KEY, normalized.drafts);
  let okR = writeJson(LOCAL_REVIEW_DRAFTS_KEY, normalized.reviewDrafts);
  if (!okR) {
    // Quota fallback: strip heavy examSnapshot for entries that have a relativePath
    const slimmed = {};
    for (const [k, v] of Object.entries(normalized.reviewDrafts || {})) {
      slimmed[k] = v?.relativePath ? { ...v, examSnapshot: null } : v;
    }
    okR = writeJson(LOCAL_REVIEW_DRAFTS_KEY, slimmed);
  }
  const okMeta = writeJson(LOCAL_ARENA_META_KEY, {
    updatedAt: normalized.updatedAt,
    deletedDrafts: normalized.deletedDrafts,
    deletedReviewDrafts: normalized.deletedReviewDrafts,
  });
  // Clear legacy single-object key once migrated cleanly into v2 map
  if (okR) {
    try {
      localStorage.removeItem(LOCAL_LEGACY_REVIEW_DRAFT_KEY);
    } catch {
      // ignore
    }
  }
  return okH && okM && okD && okR && okMeta;
}

export function getInitialArenaState() {
  const local = readLocalArenaState();
  const cachedCloud = getCachedCloudDocs()?.[SYNC_KEYS.ARENA_STATE];
  if (cachedCloud && typeof cachedCloud === 'object') {
    const merged = mergeArenaStatePayload(local, cachedCloud);
    writeLocalArenaState(merged);
    return merged;
  }
  return local || createEmptyArenaState();
}

export function serializeArenaStateForDisk(state) {
  const normalized = normalizeArenaStatePayload(state);
  return JSON.stringify(
    {
      schemaVersion: normalized.schemaVersion,
      updatedAt: normalized.updatedAt || new Date().toISOString(),
      history: normalized.history,
      mistakes: normalized.mistakes,
      drafts: normalized.drafts,
      reviewDrafts: normalized.reviewDrafts,
      deletedDrafts: normalized.deletedDrafts,
      deletedReviewDrafts: normalized.deletedReviewDrafts,
    },
    null,
    2
  );
}

/**
 * Union-merge localStorage with Electron disk exam_arena_history.json
 * (or legacy Supabase Storage exam_arena_history.json on Web).
 * Never blindly overwrites local entries with stale remote/disk data.
 */
export async function hydrateArenaStateFromWorkspace({
  isElectron = false,
  currentState = null,
} = {}) {
  let working = currentState
    ? normalizeArenaStatePayload(currentState)
    : getInitialArenaState();
  let loadedFromDisk = false;
  let diskWasBehind = false;

  if (isElectron && window.electronAPI?.readFileContent) {
    const res = await window.electronAPI.readFileContent(ARENA_PATHS.HISTORY_JSON);
    if (res?.success && res.content) {
      try {
        const diskParsed = JSON.parse(res.content);
        const beforeSig = `${working.history.length}:${working.mistakes.length}:${Object.keys(working.drafts).length}:${Object.keys(working.reviewDrafts).length}`;
        const diskNorm = normalizeArenaStatePayload(diskParsed);
        const diskSig = `${diskNorm.history.length}:${diskNorm.mistakes.length}:${Object.keys(diskNorm.drafts).length}:${Object.keys(diskNorm.reviewDrafts).length}`;
        working = mergeArenaStatePayload(working, diskNorm);
        const afterSig = `${working.history.length}:${working.mistakes.length}:${Object.keys(working.drafts).length}:${Object.keys(working.reviewDrafts).length}`;
        loadedFromDisk = true;
        if (afterSig !== diskSig || (beforeSig !== diskSig && afterSig === beforeSig)) {
          diskWasBehind = true;
        }
      } catch {
        // ignore malformed disk JSON
      }
    }
    if (diskWasBehind && window.electronAPI?.writeFileContent) {
      await window.electronAPI.writeFileContent({
        relativePath: ARENA_PATHS.HISTORY_JSON,
        content: serializeArenaStateForDisk(working),
      }).catch(() => {});
    }
  } else if (getAssetManifestEntry(ARENA_PATHS.HISTORY_JSON)) {
    const res = await fetchCloudAssetText(ARENA_PATHS.HISTORY_JSON);
    if (res?.success && res.content) {
      try {
        const remoteParsed = JSON.parse(res.content);
        working = mergeArenaStatePayload(working, remoteParsed);
      } catch {
        // ignore malformed cloud JSON
      }
    }
  }

  writeLocalArenaState(working);
  return { state: working, loadedFromDisk };
}

/**
 * Persists merged Arena state to localStorage, Electron disk JSON (checking result!),
 * and Supabase Realtime doc (SYNC_KEYS.ARENA_STATE).
 */
export async function persistArenaState(
  nextState,
  {
    isElectron = false,
    immediateCloud = false,
    cloudDelayMs = 250,
    writeDisk = true,
  } = {}
) {
  const normalized = normalizeArenaStatePayload({
    ...nextState,
    updatedAt: nextState?.updatedAt || new Date().toISOString(),
  });
  writeLocalArenaState(normalized);

  const cloudPromise = pushCloudDoc(SYNC_KEYS.ARENA_STATE, normalized, {
    immediate: immediateCloud,
    delayMs: cloudDelayMs,
  });

  let diskOk = true;
  let diskError = '';
  if (writeDisk && isElectron && window.electronAPI?.writeFileContent) {
    try {
      const res = await window.electronAPI.writeFileContent({
        relativePath: ARENA_PATHS.HISTORY_JSON,
        content: serializeArenaStateForDisk(normalized),
      });
      if (!res?.success) {
        diskOk = false;
        diskError = res?.error || '本機寫入 exam_arena_history.json 失敗';
      }
    } catch (err) {
      diskOk = false;
      diskError = err?.message || '本機寫入 exam_arena_history.json 失敗';
    }
  }

  const cloudRes = await cloudPromise;
  return {
    state: normalized,
    diskOk,
    diskError,
    cloudRes,
  };
}
