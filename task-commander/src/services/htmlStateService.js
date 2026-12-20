import { normalizeWorkspacePath } from '../utils/markdownLinkUtils';
import {
  SYNC_KEYS,
  pushCloudDoc,
  mergeHtmlStatesPayload,
  sanitizeHtmlEntries,
  isReservedStorageKey,
} from './cloudSyncService';

const STORAGE_KEY = 'tc_html_states_v1';
const MAX_FILES = 200;
const MAX_FILE_STATE_BYTES = 128 * 1024;
const MAX_TOTAL_STATE_BYTES = 1.5 * 1024 * 1024;

const updateListeners = new Set();
let localSaveSeq = 0;
let pendingCloudSeq = 0;

export { isReservedStorageKey };

export function normalizeHtmlStateKey(filePath) {
  return normalizeWorkspacePath(filePath);
}

function estimateUtf8Bytes(str) {
  if (typeof TextEncoder !== 'undefined') {
    return new TextEncoder().encode(str).length;
  }
  return str.length * 2;
}

export function canonicalizeHtmlEntries(entries = {}) {
  const clean = sanitizeHtmlEntries(entries);
  const sorted = {};
  for (const key of Object.keys(clean).sort()) {
    sorted[key] = clean[key];
  }
  return JSON.stringify(sorted);
}

export function loadHtmlStatesStore() {
  try {
    const raw = localStorage.getItem(STORAGE_KEY);
    if (!raw) return { states: {}, updatedAt: null };
    const parsed = JSON.parse(raw);
    if (parsed && typeof parsed === 'object' && parsed.states && typeof parsed.states === 'object') {
      return {
        states: parsed.states,
        updatedAt: parsed.updatedAt || null,
      };
    }
  } catch {}
  return { states: {}, updatedAt: null };
}

function trimStoreToLimits(states) {
  const sorted = Object.entries(states || {})
    .sort((a, b) => Date.parse(b[1]?.updatedAt || 0) - Date.parse(a[1]?.updatedAt || 0))
    .slice(0, MAX_FILES);

  const kept = {};
  let totalBytes = 2;
  for (const [k, v] of sorted) {
    const entryBytes = estimateUtf8Bytes(JSON.stringify([k, v]));
    if (Object.keys(kept).length > 0 && totalBytes + entryBytes > MAX_TOTAL_STATE_BYTES) {
      break;
    }
    kept[k] = v;
    totalBytes += entryBytes;
  }
  return kept;
}

function persistLocalStore(store) {
  try {
    const trimmed = trimStoreToLimits(store.states || {});
    localStorage.setItem(STORAGE_KEY, JSON.stringify({
      states: trimmed,
      updatedAt: store.updatedAt || new Date().toISOString(),
    }));
  } catch {}
}

function emitUpdate(updatedKeys) {
  if (!Array.isArray(updatedKeys) || updatedKeys.length === 0) return;
  updateListeners.forEach((cb) => {
    try { cb(updatedKeys); } catch {}
  });
}

export function subscribeHtmlStateUpdates(cb) {
  updateListeners.add(cb);
  return () => updateListeners.delete(cb);
}

export function getHtmlStateRecord(filePath) {
  const key = normalizeHtmlStateKey(filePath);
  if (!key) return null;
  const store = loadHtmlStatesStore();
  const rec = store.states[key];
  if (!rec || typeof rec !== 'object') return null;
  return {
    entries: sanitizeHtmlEntries(rec.entries),
    updatedAt: rec.updatedAt || null,
  };
}

export function getHtmlStatesPayload() {
  const store = loadHtmlStatesStore();
  return {
    states: trimStoreToLimits(store.states || {}),
    updatedAt: store.updatedAt || new Date().toISOString(),
  };
}

export function saveHtmlState(filePath, rawEntries, { immediateCloud = false } = {}) {
  const key = normalizeHtmlStateKey(filePath);
  if (!key) {
    return { saved: false, reason: 'invalid-key', promise: Promise.resolve({ success: false }) };
  }

  const cleanEntries = sanitizeHtmlEntries(rawEntries);
  const serializedEntries = canonicalizeHtmlEntries(cleanEntries);
  if (estimateUtf8Bytes(serializedEntries) > MAX_FILE_STATE_BYTES) {
    return {
      saved: false,
      reason: 'too-large',
      error: '互動紀錄超過 128 KB 上限，未同步保存',
      promise: Promise.resolve({ success: false, error: 'too-large' }),
    };
  }

  const store = loadHtmlStatesStore();
  const prevRec = store.states[key];
  const prevSerialized = prevRec ? canonicalizeHtmlEntries(prevRec.entries) : null;

  if (prevSerialized === serializedEntries) {
    if (immediateCloud && pendingCloudSeq > 0) {
      const seq = pendingCloudSeq;
      pendingCloudSeq = 0;
      const promise = pushCloudDoc(SYNC_KEYS.HTML_STATES, getHtmlStatesPayload(), { immediate: true })
        .then((res) => {
          if (!res?.success && !res?.authRequired && !res?.offline && !res?.unconfigured && pendingCloudSeq === 0) {
            pendingCloudSeq = seq;
          }
          return res;
        });
      return { saved: true, unchanged: true, record: prevRec, promise };
    }
    return { saved: true, unchanged: true, record: prevRec, promise: null };
  }

  const nowIso = new Date().toISOString();
  const nextRecord = {
    entries: cleanEntries,
    updatedAt: nowIso,
  };

  const nextStates = trimStoreToLimits({
    ...store.states,
    [key]: nextRecord,
  });

  const nextPayload = {
    states: nextStates,
    updatedAt: nowIso,
  };

  persistLocalStore(nextPayload);
  localSaveSeq += 1;
  const seq = localSaveSeq;
  pendingCloudSeq = seq;

  const promise = pushCloudDoc(SYNC_KEYS.HTML_STATES, nextPayload, {
    immediate: immediateCloud,
    delayMs: 600,
  }).then((res) => {
    if ((res?.success || res?.authRequired || res?.offline || res?.unconfigured) && pendingCloudSeq <= seq) {
      pendingCloudSeq = 0;
    }
    return res;
  });

  return { saved: true, unchanged: false, record: nextRecord, promise };
}

export function flushHtmlStatesToCloud() {
  if (pendingCloudSeq <= 0) return Promise.resolve({ skipped: true });
  const seq = pendingCloudSeq;
  pendingCloudSeq = 0;
  return pushCloudDoc(SYNC_KEYS.HTML_STATES, getHtmlStatesPayload(), { immediate: true }).then((res) => {
    if (!res?.success && !res?.authRequired && !res?.offline && !res?.unconfigured && pendingCloudSeq === 0) {
      pendingCloudSeq = seq;
    }
    return res;
  });
}

export function applyRemoteHtmlStates(remotePayload) {
  if (!remotePayload || typeof remotePayload !== 'object') {
    return { store: loadHtmlStatesStore(), localHasNewer: false, updatedKeys: [] };
  }

  const localStore = loadHtmlStatesStore();
  const merged = mergeHtmlStatesPayload(localStore, remotePayload, MAX_FILES);
  const nextStates = trimStoreToLimits(merged.states);
  const nextStore = {
    states: nextStates,
    updatedAt: merged.updatedAt,
  };

  const updatedKeys = [];
  const allKeys = new Set([
    ...Object.keys(localStore.states || {}),
    ...Object.keys(nextStates || {}),
  ]);
  for (const key of allKeys) {
    const prevRec = localStore.states?.[key];
    const nextRec = nextStates?.[key];
    const prevJson = prevRec ? canonicalizeHtmlEntries(prevRec.entries) : null;
    const nextJson = nextRec ? canonicalizeHtmlEntries(nextRec.entries) : null;
    if (prevJson !== nextJson) {
      updatedKeys.push(key);
    }
  }

  persistLocalStore(nextStore);
  emitUpdate(updatedKeys);

  return {
    store: nextStore,
    localHasNewer: merged.localHasNewer,
    updatedKeys,
  };
}
