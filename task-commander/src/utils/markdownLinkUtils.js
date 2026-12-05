/**
 * Pure utilities for resolving Markdown hyperlinks inside ArtifactViewerModal
 * without browser-only or side-effectful imports.
 */

const KNOWN_WORKSPACE_ROOT_DIRS = [
  'Study_Materials',
  'Test_Bank',
  'Reference',
  'Review_Dashboard',
  'Practice_Code',
];

const EXTERNAL_BINARY_RE = /\.(pptx?|docx?|xlsx?|csv|zip|rar|7z|mp4|mov|mp3|wav)$/i;

/**
 * Normalize a workspace-relative path to forward-slash form without leading "./" or "/".
 */
export function normalizeWorkspacePath(relPath) {
  return String(relPath || '')
    .trim()
    .replace(/\\/g, '/')
    .replace(/^(?:\.\/)+/, '')
    .replace(/^\/+/, '')
    .replace(/\/{2,}/g, '/');
}

/**
 * Safely decode percent-encoded URI components, falling back to the original string on URIError.
 */
export function safeDecodeURIComponent(str) {
  if (typeof str !== 'string' || !str) return '';
  try {
    return decodeURIComponent(str);
  } catch {
    return str;
  }
}

function collapsePathSegments(segments, initialStack = []) {
  const stack = [...initialStack];
  for (const rawSeg of segments) {
    const seg = safeDecodeURIComponent(rawSeg);
    if (!seg || seg === '.') continue;
    if (seg === '..') {
      if (stack.length > 0) stack.pop();
      continue;
    }
    stack.push(seg);
  }
  return stack.join('/');
}

/**
 * Resolve an href clicked inside a rendered Markdown document.
 * Returns one of:
 * - { type: 'noop' }
 * - { type: 'anchor', hash, rawHash }
 * - { type: 'external', url }
 * - { type: 'workspace-file', path, hash }
 * - { type: 'unsupported', href }
 */
export function resolveMarkdownLink(href, currentFilePath = '') {
  const trimmed = String(href || '').trim();
  if (!trimmed || /^(javascript|vbscript|data):/i.test(trimmed)) {
    return { type: 'noop' };
  }

  if (trimmed.startsWith('#')) {
    const rawHash = trimmed.slice(1);
    return {
      type: 'anchor',
      hash: safeDecodeURIComponent(rawHash),
      rawHash,
    };
  }

  if (/^(https?:|mailto:|tel:)/i.test(trimmed)) {
    return { type: 'external', url: trimmed };
  }

  const hashIdx = trimmed.indexOf('#');
  const rawWithoutHash = hashIdx >= 0 ? trimmed.slice(0, hashIdx) : trimmed;
  const rawHash = hashIdx >= 0 ? trimmed.slice(hashIdx + 1) : '';
  const hash = safeDecodeURIComponent(rawHash);

  const queryIdx = rawWithoutHash.indexOf('?');
  const pathPart = queryIdx >= 0 ? rawWithoutHash.slice(0, queryIdx) : rawWithoutHash;

  if (/^file:\/\//i.test(pathPart)) {
    const decodedFilePath = safeDecodeURIComponent(pathPart)
      .replace(/\\/g, '/')
      .replace(/^file:\/\//i, '')
      .replace(/^\/+([A-Za-z]:\/)/, '$1');

    const rootDirsPattern = KNOWN_WORKSPACE_ROOT_DIRS.join('|');
    const studySpaceMatch = decodedFilePath.match(/Study-space\/(.+)$/i);
    const knownDirMatch = decodedFilePath.match(new RegExp(`(?:^|\\/)((?:${rootDirsPattern})\\/.+)$`, 'i'));
    const extracted = studySpaceMatch?.[1] || knownDirMatch?.[1] || '';

    if (!extracted) {
      return { type: 'unsupported', href: trimmed };
    }

    const resolvedPath = collapsePathSegments(extracted.split('/'));
    if (!resolvedPath) {
      return { type: 'unsupported', href: trimmed };
    }
    return { type: 'workspace-file', path: resolvedPath, hash };
  }

  const normalizedPart = pathPart.replace(/\\/g, '/');
  let initialStack = [];
  if (!normalizedPart.startsWith('/')) {
    const curSegments = normalizeWorkspacePath(currentFilePath).split('/').filter(Boolean);
    if (curSegments.length > 0) {
      curSegments.pop(); // remove current filename to get directory segments
    }
    initialStack = curSegments;
  }

  const resolvedPath = collapsePathSegments(normalizedPart.split('/'), initialStack);
  if (!resolvedPath) {
    return { type: 'noop' };
  }

  return { type: 'workspace-file', path: resolvedPath, hash };
}

/**
 * Check whether a file extension should be opened by an external desktop app instead of inline preview.
 */
export function isExternallyOpenedBinary(relPath) {
  return EXTERNAL_BINARY_RE.test(String(relPath || '').trim());
}

/**
 * Build a viewer file descriptor for a workspace-relative path, matching known deliverables when available.
 */
export function buildViewerFileFromPath(relPath, deliverables = [], fallbackCourse = '', initialHash = '') {
  const normPath = normalizeWorkspacePath(relPath);
  const list = Array.isArray(deliverables) ? deliverables : [];

  const exactMatch = list.find((d) => normalizeWorkspacePath(d?.path) === normPath);
  const matched = exactMatch || list.find(
    (d) => normalizeWorkspacePath(d?.path).toLowerCase() === normPath.toLowerCase()
  );

  if (matched) {
    return {
      ...matched,
      ...(initialHash ? { initialHash } : {}),
    };
  }

  const segments = normPath.split('/').filter(Boolean);
  const filename = segments[segments.length - 1] || normPath || '未命名檔案';
  const inferredParentDir = segments.length >= 2 ? segments[segments.length - 2] : '';

  return {
    title: filename,
    path: normPath,
    course: fallbackCourse || inferredParentDir || 'Study-space',
    ...(initialHash ? { initialHash } : {}),
  };
}

