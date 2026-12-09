import { normalizeWorkspacePath } from '../utils/markdownLinkUtils';
import {
  SYNC_KEYS,
  pushCloudDoc,
  mergeReadingPositionsPayload,
} from './cloudSyncService';

const STORAGE_KEY = 'tc_reading_positions_v1';
const MAX_ENTRIES = 400;

export function normalizeReadingKey(filePath) {
  return normalizeWorkspacePath(filePath);
}

export function loadReadingPositionsStore() {
  try {
    const raw = localStorage.getItem(STORAGE_KEY);
    if (!raw) return { positions: {}, updatedAt: null };
    const parsed = JSON.parse(raw);
    if (parsed && typeof parsed === 'object' && parsed.positions && typeof parsed.positions === 'object') {
      return {
        positions: parsed.positions,
        updatedAt: parsed.updatedAt || null,
      };
    }
  } catch {}
  return { positions: {}, updatedAt: null };
}

function persistLocalStore(store) {
  try {
    localStorage.setItem(STORAGE_KEY, JSON.stringify({
      positions: store.positions || {},
      updatedAt: store.updatedAt || new Date().toISOString(),
    }));
  } catch {}
}

export function getReadingPosition(filePath) {
  const key = normalizeReadingKey(filePath);
  if (!key) return null;
  const store = loadReadingPositionsStore();
  return store.positions[key] || null;
}

export function getReadingPositionsPayload() {
  const store = loadReadingPositionsStore();
  return {
    positions: store.positions,
    updatedAt: store.updatedAt || new Date().toISOString(),
  };
}

export function saveReadingPosition(filePath, snapshot, { immediateCloud = false } = {}) {
  const key = normalizeReadingKey(filePath);
  if (!key || !snapshot || typeof snapshot !== 'object') return null;

  const scrollTop = Math.max(0, Math.round(Number(snapshot.scrollTop) || 0));
  const rawRatio = Number(snapshot.scrollRatio);
  const scrollRatio = Number.isFinite(rawRatio) ? Math.min(1, Math.max(0, Number(rawRatio.toFixed(4)))) : 0;
  const scrollHeight = Math.max(0, Math.round(Number(snapshot.scrollHeight) || 0));
  const viewportWidth = Math.max(0, Math.round(Number(snapshot.viewportWidth) || 0));
  const nowIso = new Date().toISOString();

  const entry = {
    scrollTop,
    scrollRatio,
    scrollHeight,
    viewportWidth,
    updatedAt: nowIso,
  };

  if (snapshot.anchorId) {
    entry.anchorId = String(snapshot.anchorId).slice(0, 120);
    entry.anchorOffset = Math.round(Number(snapshot.anchorOffset) || 0);
  }
  if (Number.isInteger(snapshot.headingIndex) && snapshot.headingIndex >= 0) {
    entry.headingIndex = snapshot.headingIndex;
    entry.headingOffset = Math.round(Number(snapshot.headingOffset) || 0);
  }

  const store = loadReadingPositionsStore();
  const prevEntry = store.positions[key];

  // Skip redundant writes when file was never scrolled past top and has no prior non-zero bookmark
  if (scrollTop === 0 && scrollRatio === 0 && (!prevEntry || ((prevEntry.scrollTop || 0) === 0 && (prevEntry.scrollRatio || 0) === 0))) {
    return null;
  }

  // Skip redundant cloud pushes if position barely changed and not an immediate flush
  if (!immediateCloud && prevEntry && Math.abs((prevEntry.scrollTop || 0) - scrollTop) < 6 && prevEntry.anchorId === entry.anchorId) {
    return prevEntry;
  }

  const nextPositions = {
    ...store.positions,
    [key]: entry,
  };

  // Trim oldest entries when exceeding MAX_ENTRIES
  const keys = Object.keys(nextPositions);
  if (keys.length > MAX_ENTRIES) {
    keys
      .sort((a, b) => Date.parse(nextPositions[b]?.updatedAt || 0) - Date.parse(nextPositions[a]?.updatedAt || 0))
      .slice(MAX_ENTRIES)
      .forEach((oldKey) => { delete nextPositions[oldKey]; });
  }

  const nextPayload = {
    positions: nextPositions,
    updatedAt: nowIso,
  };

  persistLocalStore(nextPayload);
  pushCloudDoc(SYNC_KEYS.READING_POSITIONS, nextPayload, {
    immediate: immediateCloud,
    delayMs: 1200,
  });

  return entry;
}

export function applyRemoteReadingPositions(remotePayload) {
  if (!remotePayload || typeof remotePayload !== 'object') {
    return { store: loadReadingPositionsStore(), localHasNewer: false };
  }
  const localStore = loadReadingPositionsStore();
  const merged = mergeReadingPositionsPayload(localStore, remotePayload, MAX_ENTRIES);
  const nextStore = {
    positions: merged.positions,
    updatedAt: merged.updatedAt,
  };
  persistLocalStore(nextStore);
  return {
    store: nextStore,
    localHasNewer: merged.localHasNewer,
  };
}
