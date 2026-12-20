import assert from 'node:assert/strict';
import vm from 'node:vm';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

import {
  injectHtmlStateBridge,
  safeJsonForInlineScript,
  createHtmlBridgeToken,
} from '../src/utils/htmlStateBridge.js';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const workspaceRoot = path.resolve(__dirname, '../..');

function extractBridgeScript(html) {
  const match = html.match(/<script data-tc-storage-bridge="1">([\s\S]*?)<\/script>/);
  assert.ok(match, 'Bridge script tag must be injected');
  return match[1];
}

function createMockIframeWindow({ nativeStorageThrows = false, nativeInitial = {} } = {}) {
  const postedMessages = [];
  const listeners = new Map();
  const dispatchedEvents = [];
  const nativeMap = new Map(Object.entries(nativeInitial));

  const nativeStorage = {
    getItem: (k) => (nativeMap.has(String(k)) ? nativeMap.get(String(k)) : null),
    setItem: (k, v) => nativeMap.set(String(k), String(v)),
    removeItem: (k) => nativeMap.delete(String(k)),
    clear: () => nativeMap.clear(),
  };

  const win = {
    parent: {
      postMessage: (msg, targetOrigin) => postedMessages.push({ msg, targetOrigin }),
    },
    addEventListener: (type, fn) => {
      if (!listeners.has(type)) listeners.set(type, []);
      listeners.get(type).push(fn);
    },
    dispatchEvent: (ev) => {
      dispatchedEvents.push(ev);
    },
    CustomEvent: class MockCustomEvent {
      constructor(type, init) {
        this.type = type;
        this.detail = init?.detail;
      }
    },
  };

  Object.defineProperty(win, 'localStorage', {
    configurable: true,
    enumerable: true,
    get() {
      if (nativeStorageThrows) {
        throw new Error("SecurityError: Failed to read the 'localStorage' property from 'Window'");
      }
      return nativeStorage;
    },
  });

  win.window = win;
  const ctx = vm.createContext(win);

  return {
    win,
    ctx,
    postedMessages,
    dispatchedEvents,
    nativeMap,
    sendMessage(data, source = win.parent) {
      for (const fn of listeners.get('message') || []) {
        fn({ source, data });
      }
    },
  };
}

// 1. Test safeJsonForInlineScript escapes closing script tag & line separators
{
  const escaped = safeJsonForInlineScript({ a: '</script><script>alert(1)</script>\u2028\u2029&' });
  assert.ok(!escaped.includes('</script>'), 'Must escape </script>');
  assert.ok(!escaped.includes('\u2028'), 'Must escape U+2028');
  assert.ok(!escaped.includes('\u2029'), 'Must escape U+2029');
  assert.deepEqual(
    JSON.parse(escaped),
    { a: '</script><script>alert(1)</script>\u2028\u2029&' },
    'Escaped JSON must round-trip identically'
  );
}

// 2. Test injection ignores comment-wrapped <head> and works on real DS_期末背誦表.html
{
  const commented = '<!doctype html><!-- <head> --><head lang="zh"><title>X</title></head>';
  const injected = injectHtmlStateBridge(commented, {
    fileKey: 'Study_Materials/test.html',
    channelToken: 'tok-1',
    initialEntries: {},
    hasPersistedRecord: false,
  });
  const commentEnd = injected.indexOf('-->');
  const scriptPos = injected.indexOf('data-tc-storage-bridge="1"');
  assert.ok(scriptPos > commentEnd, 'Must inject after real <head>, not inside HTML comment');

  const noHead = '<div>hello</div>';
  const injectedNoHead = injectHtmlStateBridge(noHead, {
    fileKey: 'Study_Materials/nohead.html',
    channelToken: 'tok-2',
    initialEntries: {},
    hasPersistedRecord: false,
  });
  assert.ok(injectedNoHead.startsWith('<script data-tc-storage-bridge="1">'), 'Should prepend when no head/html/doctype exists');

  const dsHtmlPath = path.join(workspaceRoot, 'Study_Materials/資料結構/DS_期末背誦表.html');
  const dsRaw = fs.readFileSync(dsHtmlPath, 'utf-8');
  const dsInjected = injectHtmlStateBridge(dsRaw, {
    fileKey: 'Study_Materials/資料結構/DS_期末背誦表.html',
    channelToken: createHtmlBridgeToken(),
    initialEntries: { ds_final_recitation_checks_v1: '{"q1":true,"q5":true}' },
    hasPersistedRecord: true,
  });
  const headPos = dsInjected.toLowerCase().indexOf('<head>');
  const dsScriptPos = dsInjected.indexOf('data-tc-storage-bridge="1"');
  const firstUserScriptPos = dsInjected.indexOf('<script>', headPos);
  assert.ok(dsScriptPos > headPos && dsScriptPos < firstUserScriptPos, 'Bridge must run before DS_期末背誦表.html script');
  assert.ok(dsRaw.indexOf('data-tc-storage-bridge') === -1, 'Original DS HTML must remain unmodified');
}

// 3. Test Electron file:// opaque-origin scenario where native window.localStorage throws SecurityError
{
  const fileKey = 'Study_Materials/資料結構/DS_期末背誦表.html';
  const token = 'electron-tok';
  const injected = injectHtmlStateBridge('<html><head></head><body></body></html>', {
    fileKey,
    channelToken: token,
    initialEntries: {},
    hasPersistedRecord: false,
  });
  const script = extractBridgeScript(injected);
  const env = createMockIframeWindow({ nativeStorageThrows: true });
  vm.runInContext(script, env.ctx);

  assert.equal(env.win.localStorage.getItem('ds_final_recitation_checks_v1'), null);
  env.win.localStorage.setItem('ds_final_recitation_checks_v1', JSON.stringify({ q1: true, q2: true }));
  assert.equal(env.postedMessages.length, 1);
  assert.equal(env.postedMessages[0].msg.type, 'tc-html-state-change');
  assert.equal(env.postedMessages[0].msg.token, token);
  assert.equal(env.postedMessages[0].msg.fileKey, fileKey);
  assert.equal(env.postedMessages[0].msg.op, 'set');
  assert.deepEqual(JSON.parse(JSON.stringify(env.postedMessages[0].msg.entries)), {
    ds_final_recitation_checks_v1: '{"q1":true,"q2":true}',
  });

  // Simulate closing and reopening with saved state
  const persistedEntries = env.postedMessages[0].msg.entries;
  const reopenInjected = injectHtmlStateBridge('<html><head></head><body></body></html>', {
    fileKey,
    channelToken: 'electron-tok-2',
    initialEntries: persistedEntries,
    hasPersistedRecord: true,
  });
  const env2 = createMockIframeWindow({ nativeStorageThrows: true });
  vm.runInContext(extractBridgeScript(reopenInjected), env2.ctx);
  assert.equal(env2.win.localStorage.getItem('ds_final_recitation_checks_v1'), '{"q1":true,"q2":true}');
  assert.equal(env2.win.localStorage.length, 1);
  assert.equal(env2.win.localStorage.key(0), 'ds_final_recitation_checks_v1');

  // Test removeItem (like ECON_期中背誦表.html reset)
  env2.win.localStorage.removeItem('ds_final_recitation_checks_v1');
  assert.equal(env2.win.localStorage.getItem('ds_final_recitation_checks_v1'), null);
  assert.equal(env2.postedMessages.length, 1);
  assert.equal(env2.postedMessages[0].msg.op, 'remove');
  assert.deepEqual(JSON.parse(JSON.stringify(env2.postedMessages[0].msg.entries)), {});

  // Test redundant removeItem on already-reset record does NOT spam messages
  env2.win.localStorage.removeItem('ds_final_recitation_checks_v1');
  assert.equal(env2.postedMessages.length, 1);

  // Test localStorage.foo direct assignment & Object.keys
  env2.win.localStorage.custom_note = 'abc';
  assert.equal(env2.win.localStorage.custom_note, 'abc');
  assert.deepEqual(JSON.parse(JSON.stringify(Object.keys(env2.win.localStorage))), ['custom_note']);
  env2.win.localStorage.clear();
  assert.equal(env2.win.localStorage.length, 0);
}

// 4. Test Web same-origin isolation: TC keys never read/leaked/cleared, legacy non-TC key migrated once
{
  const fileKey = 'Study_Materials/資料結構/DS_期末背誦表.html';
  const nativeInitial = {
    'sb-abc-auth-token': 'SECRET_TOKEN',
    'tc_cloud_docs_cache_v1': '{"x":1}',
    'wt_sticky_notes': '[]',
    'ds_final_recitation_checks_v1': '{"q9":true}',
  };

  // Case A: First open with no cloud record -> migrates ds_final_recitation_checks_v1, blocks TC keys
  const firstOpen = injectHtmlStateBridge('<html><head></head><body></body></html>', {
    fileKey,
    channelToken: 'web-tok-1',
    initialEntries: {},
    hasPersistedRecord: false,
  });
  const envA = createMockIframeWindow({ nativeStorageThrows: false, nativeInitial });
  vm.runInContext(extractBridgeScript(firstOpen), envA.ctx);

  assert.equal(envA.win.localStorage.getItem('sb-abc-auth-token'), null);
  assert.equal(envA.win.localStorage.getItem('tc_cloud_docs_cache_v1'), null);
  assert.equal(envA.win.localStorage.getItem('wt_sticky_notes'), null);
  assert.equal(envA.win.localStorage.getItem('ds_final_recitation_checks_v1'), '{"q9":true}');
  assert.equal(envA.postedMessages.length, 1);
  assert.equal(envA.postedMessages[0].msg.op, 'migrate');

  // localStorage.clear() must NOT clear real parent nativeStorage!
  envA.win.localStorage.clear();
  assert.equal(envA.nativeMap.get('sb-abc-auth-token'), 'SECRET_TOKEN');
  assert.equal(envA.nativeMap.get('tc_cloud_docs_cache_v1'), '{"x":1}');

  // Case B: Already reset on another device (hasPersistedRecord = true, entries = {}) -> MUST NOT resurrect legacy key!
  const resetOpen = injectHtmlStateBridge('<html><head></head><body></body></html>', {
    fileKey,
    channelToken: 'web-tok-2',
    initialEntries: {},
    hasPersistedRecord: true,
  });
  const envB = createMockIframeWindow({ nativeStorageThrows: false, nativeInitial });
  vm.runInContext(extractBridgeScript(resetOpen), envB.ctx);
  assert.equal(envB.win.localStorage.getItem('ds_final_recitation_checks_v1'), null);
  assert.equal(envB.postedMessages.length, 0);

  // Case C: Token mismatch & wrong source rejected on tc-html-state-sync
  envB.sendMessage({ type: 'tc-html-state-sync', token: 'wrong', fileKey, entries: { ds_final_recitation_checks_v1: '{"q1":true}' } });
  assert.equal(envB.dispatchedEvents.length, 0);
  envB.sendMessage({ type: 'tc-html-state-sync', token: 'web-tok-2', fileKey, entries: { ds_final_recitation_checks_v1: '{"q1":true}' } }, {});
  assert.equal(envB.dispatchedEvents.length, 0);
  envB.sendMessage({ type: 'tc-html-state-sync', token: 'web-tok-2', fileKey, entries: { ds_final_recitation_checks_v1: '{"q1":true}', 'tc_secret': 'nope' } });
  assert.equal(envB.dispatchedEvents.length, 1);
  assert.equal(envB.win.localStorage.getItem('ds_final_recitation_checks_v1'), '{"q1":true}');
  assert.equal(envB.win.localStorage.getItem('tc_secret'), null);
}

console.log('ALL htmlStateBridge tests passed!');
