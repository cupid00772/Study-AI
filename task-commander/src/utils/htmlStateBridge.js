const RESERVED_KEY_RE = /^(tc_|sb-|wt_|supabase\.|__tc_)/i;

export function safeJsonForInlineScript(value) {
  return JSON.stringify(value)
    .replace(/</g, '\\u003c')
    .replace(/>/g, '\\u003e')
    .replace(/&/g, '\\u0026')
    .replace(/\u2028/g, '\\u2028')
    .replace(/\u2029/g, '\\u2029');
}

export function createHtmlBridgeToken() {
  if (typeof globalThis.crypto?.randomUUID === 'function') {
    return globalThis.crypto.randomUUID();
  }
  return `tc-${Date.now().toString(36)}-${Math.random().toString(36).slice(2, 10)}`;
}

function buildBridgeScript({ fileKey, channelToken, initialEntries, hasPersistedRecord }) {
  const safeFileKey = safeJsonForInlineScript(String(fileKey || ''));
  const safeToken = safeJsonForInlineScript(String(channelToken || ''));
  const safeHasRecord = hasPersistedRecord ? 'true' : 'false';
  const cleanInitial = {};
  if (initialEntries && typeof initialEntries === 'object' && !Array.isArray(initialEntries)) {
    for (const [k, v] of Object.entries(initialEntries)) {
      if (!k || RESERVED_KEY_RE.test(k) || typeof v !== 'string') continue;
      cleanInitial[k] = v;
    }
  }
  const safeEntries = safeJsonForInlineScript(cleanInitial);

  return `<script data-tc-storage-bridge="1">(function(){
if(window.__tcStorageBridgeActive)return;
window.__tcStorageBridgeActive=true;
var FILE_KEY=${safeFileKey};
var TOKEN=${safeToken};
var RESERVED=/^(tc_|sb-|wt_|supabase\\.|__tc_)/i;
var hasRecord=${safeHasRecord};
var store=Object.create(null);
var initData=${safeEntries};
for(var ik in initData){if(Object.prototype.hasOwnProperty.call(initData,ik)&&typeof initData[ik]==='string'&&!RESERVED.test(ik)){store[ik]=initData[ik];}}
var nativeStorage=null;
try{nativeStorage=window.localStorage;}catch(e){nativeStorage=null;}
function snapshot(){
var out={};
for(var k in store){if(Object.prototype.hasOwnProperty.call(store,k)&&!RESERVED.test(k)){out[k]=store[k];}}
return out;
}
function notify(op,key){
try{
window.parent.postMessage({type:'tc-html-state-change',token:TOKEN,fileKey:FILE_KEY,op:op,key:key==null?null:String(key),entries:snapshot()},'*');
}catch(e){}
}
function keys(){return Object.keys(store);}
function readLegacyIfAllowed(k){
if(hasRecord||!nativeStorage||RESERVED.test(k))return null;
try{
var val=nativeStorage.getItem(k);
if(typeof val==='string'){
store[k]=val;
notify('migrate',k);
return val;
}
}catch(e){}
return null;
}
var proto={
getItem:function(key){
var k=String(key);
if(RESERVED.test(k))return null;
if(Object.prototype.hasOwnProperty.call(store,k))return store[k];
return readLegacyIfAllowed(k);
},
setItem:function(key,value){
var k=String(key);
if(RESERVED.test(k))return;
var v=String(value);
var changed=!(Object.prototype.hasOwnProperty.call(store,k)&&store[k]===v);
store[k]=v;
hasRecord=true;
if(changed)notify('set',k);
},
removeItem:function(key){
var k=String(key);
if(RESERVED.test(k))return;
var existed=Object.prototype.hasOwnProperty.call(store,k);
var hadRecord=hasRecord;
delete store[k];
hasRecord=true;
if(existed||!hadRecord)notify('remove',k);
},
clear:function(){
var hadKeys=keys().length>0;
store=Object.create(null);
hasRecord=true;
if(hadKeys)notify('clear',null);
},
key:function(index){
var list=keys();
var i=Number(index);
if(!isFinite(i)||i<0||i>=list.length)return null;
return list[Math.floor(i)]||null;
}
};
Object.defineProperty(proto,'length',{enumerable:false,configurable:true,get:function(){return keys().length;}});
var api=Object.create(proto);
var exposed=api;
if(typeof Proxy==='function'){
exposed=new Proxy(api,{
get:function(target,prop){
if(typeof prop==='symbol')return target[prop];
if(prop in target)return target[prop];
if(prop==='then')return undefined;
var val=target.getItem(prop);
return val===null?undefined:val;
},
set:function(target,prop,value){
if(typeof prop==='symbol')return false;
if(prop in target)return false;
target.setItem(prop,value);
return true;
},
deleteProperty:function(target,prop){
if(typeof prop==='symbol')return false;
target.removeItem(prop);
return true;
},
has:function(target,prop){
if(typeof prop==='symbol')return prop in target;
return (prop in target)||Object.prototype.hasOwnProperty.call(store,String(prop));
},
ownKeys:function(){return keys();},
getOwnPropertyDescriptor:function(target,prop){
if(typeof prop==='string'&&Object.prototype.hasOwnProperty.call(store,prop)){
return{value:store[prop],writable:true,enumerable:true,configurable:true};
}
return Object.getOwnPropertyDescriptor(target,prop);
}
});
}
try{
Object.defineProperty(window,'localStorage',{configurable:true,enumerable:true,get:function(){return exposed;}});
}catch(e){}
window.addEventListener('message',function(ev){
if(ev.source!==window.parent||!ev.data||ev.data.type!=='tc-html-state-sync')return;
if(ev.data.token!==TOKEN||ev.data.fileKey!==FILE_KEY)return;
var next=Object.create(null);
var incoming=ev.data.entries;
if(incoming&&typeof incoming==='object'){
for(var k in incoming){if(Object.prototype.hasOwnProperty.call(incoming,k)&&typeof incoming[k]==='string'&&!RESERVED.test(k)){next[k]=incoming[k];}}
}
store=next;
hasRecord=true;
try{window.dispatchEvent(new CustomEvent('tc-storage-sync',{detail:{fileKey:FILE_KEY,entries:snapshot()}}));}catch(e){}
});
})();</script>`;
}

function findTagInsertOffset(html, tagName) {
  const lower = html.toLowerCase();
  const len = html.length;
  let i = 0;
  while (i < len) {
    const commentIdx = lower.indexOf('<!--', i);
    const ltIdx = lower.indexOf('<', i);
    if (ltIdx === -1) return -1;
    if (commentIdx !== -1 && commentIdx === ltIdx) {
      const endComment = lower.indexOf('-->', commentIdx + 4);
      if (endComment === -1) return -1;
      i = endComment + 3;
      continue;
    }
    const afterLt = lower.slice(ltIdx + 1, ltIdx + 1 + tagName.length);
    if (afterLt === tagName) {
      const nextChar = lower[ltIdx + 1 + tagName.length] || '';
      if (nextChar === '>' || /\s/.test(nextChar)) {
        const gtIdx = html.indexOf('>', ltIdx + 1);
        return gtIdx === -1 ? -1 : gtIdx + 1;
      }
    }
    i = ltIdx + 1;
  }
  return -1;
}

export function injectHtmlStateBridge(rawHtml, options) {
  const html = typeof rawHtml === 'string' ? rawHtml : '';
  if (!html) return html;
  const script = buildBridgeScript(options);

  const headEnd = findTagInsertOffset(html, 'head');
  if (headEnd !== -1) {
    return `${html.slice(0, headEnd)}${script}${html.slice(headEnd)}`;
  }

  const htmlEnd = findTagInsertOffset(html, 'html');
  if (htmlEnd !== -1) {
    return `${html.slice(0, htmlEnd)}${script}${html.slice(htmlEnd)}`;
  }

  const doctypeMatch = html.match(/^\s*<!doctype[^>]*>/i);
  if (doctypeMatch) {
    const insertAt = doctypeMatch[0].length;
    return `${html.slice(0, insertAt)}${script}${html.slice(insertAt)}`;
  }

  return `${script}${html}`;
}
