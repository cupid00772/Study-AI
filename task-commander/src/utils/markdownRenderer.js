import { marked } from 'marked';
import katex from 'katex';
import 'katex/dist/katex.min.css';

const MAX_MD_CACHE = 80;
const mdCache = new Map();

export function renderMarkdownWithKatex(content) {
  if (!content) return '';
  const source = String(content);

  if (mdCache.has(source)) {
    const cached = mdCache.get(source);
    mdCache.delete(source);
    mdCache.set(source, cached);
    return cached;
  }

  const mathTokens = [];
  const mermaidTokens = [];
  const codeTokens = [];

  // 1. 保護 Mermaid 程式碼區塊
  let tokenized = source.replace(/```mermaid\s*\r?\n([\s\S]*?)\r?\n```/g, (_match, code) => {
    const id = `%%MERMAID_BLOCK_${mermaidTokens.length}%%`;
    mermaidTokens.push(code.trim());
    return id;
  });

  // 1.5 暫時保護一般程式碼區塊與行內程式碼，避免 `$` 貨幣符號被誤判為 KaTeX 公式
  tokenized = tokenized.replace(/(```|~~~)[\s\S]*?\1/g, (match) => {
    const id = `%%CODE_TMP_${codeTokens.length}%%`;
    codeTokens.push(match);
    return id;
  });
  tokenized = tokenized.replace(/(`+)([^\r\n]+?)\1/g, (match) => {
    const id = `%%CODE_TMP_${codeTokens.length}%%`;
    codeTokens.push(match);
    return id;
  });

  // 2. Display Math: $$ ... $$
  tokenized = tokenized.replace(/\$\$([\s\S]+?)\$\$/g, (match, expr) => {
    try {
      const rendered = katex.renderToString(expr.trim(), {
        displayMode: true,
        throwOnError: false,
        strict: false,
      });
      const id = `%%KATEX_BLOCK_${mathTokens.length}%%`;
      mathTokens.push(rendered);
      return id;
    } catch {
      return match;
    }
  });

  // 3. Inline Math: $ ... $
  tokenized = tokenized.replace(/(?<!\\)\$((?:[^$\n\\]|\\.)+?)\$/g, (match, expr) => {
    try {
      const rendered = katex.renderToString(expr.trim(), {
        displayMode: false,
        throwOnError: false,
        strict: false,
      });
      const id = `%%KATEX_INLINE_${mathTokens.length}%%`;
      mathTokens.push(rendered);
      return id;
    } catch {
      return match;
    }
  });

  // 3.5 在交給 marked 解析前還原程式碼區塊與行內程式碼（保留原樣 Markdown 解析與表格跳脫）
  tokenized = tokenized.replace(/%%CODE_TMP_(\d+)%%/g, (_, idx) => {
    return codeTokens[Number(idx)] ?? '';
  });

  // 4. Marked 解析
  let html = '';
  try {
    html = marked.parse(tokenized, { gfm: true, breaks: true });
  } catch {
    html = `<pre>${source}</pre>`;
  }

  // 5. 還原 KaTeX HTML
  html = html.replace(/%%KATEX_(?:BLOCK|INLINE)_(\d+)%%/g, (_, idx) => {
    return mathTokens[Number(idx)] || '';
  });

  // 6. 還原 Mermaid 卡片容器
  html = html.replace(/(?:<p>)?%%MERMAID_BLOCK_(\d+)%%(?:<\/p>)?/g, (_, idx) => {
    const code = mermaidTokens[Number(idx)] || '';
    const encoded = encodeURIComponent(code);
    return `
      <div class="mermaid-diagram-card" data-idx="${idx}">
        <div class="mermaid-toolbar">
          <span style="display:flex;align-items:center;gap:6px;font-weight:600;">
            <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect width="18" height="18" x="3" y="3" rx="2"/><path d="M3 9h18"/><path d="M9 21V9"/></svg>
            互動式架構圖 (Tree Diagram)
          </span>
          <span style="font-size:0.72rem;opacity:0.75;">Mermaid Flowchart</span>
        </div>
        <div class="mermaid-render-area" id="mermaid-render-${idx}">
          <div class="mermaid-loading">
            <span class="mermaid-spinner"></span> 正在繪製架構圖...
          </div>
        </div>
        <div class="mermaid-raw" style="display: none;">${encoded}</div>
      </div>
    `;
  });

  // Cache result (LRU)
  if (mdCache.size >= MAX_MD_CACHE) {
    const oldestKey = mdCache.keys().next().value;
    mdCache.delete(oldestKey);
  }
  mdCache.set(source, html);

  return html;
}
