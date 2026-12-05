import { forwardRef, memo, useCallback, useEffect, useImperativeHandle, useMemo, useRef } from 'react';
import {
  getCachedMermaidSvg,
  renderMermaidSafe,
  renderMermaidErrorInto,
} from '../utils/mermaidRenderer';

/**
 * Memoized Markdown + Mermaid container.
 *
 * Key guarantees:
 * 1. Memoizes the `{ __html }` object so React 19 NEVER resets `innerHTML` on
 *    unrelated parent re-renders (e.g. fullscreen toggle, Pomodoro timer ticks,
 *    cloud sync status updates, toasts), which previously wiped out rendered
 *    Mermaid SVGs and left `.mermaid-spinner` stuck forever.
 * 2. Lazily renders off-screen Mermaid cards via IntersectionObserver and
 *    applies cached SVGs synchronously with zero spinner flicker.
 */
const MarkdownMermaidView = memo(forwardRef(function MarkdownMermaidView({
  html,
  className = 'markdown-body',
  onClick,
  mermaidEnabled = true,
  idPrefix = 'mermaid-svg',
}, forwardedRef) {
  const internalRef = useRef(null);
  const onClickRef = useRef(onClick);

  useEffect(() => {
    onClickRef.current = onClick;
  }, [onClick]);

  useImperativeHandle(forwardedRef, () => internalRef.current, []);

  const stableOnClick = useCallback((e) => {
    onClickRef.current?.(e);
  }, []);

  // Stable object identity per `html` string prevents React from touching
  // innerHTML (and destroying imperatively mounted Mermaid SVGs) on re-render.
  const htmlMarkup = useMemo(() => ({ __html: html || '' }), [html]);

  useEffect(() => {
    if (!mermaidEnabled) return undefined;
    const root = internalRef.current;
    if (!root) return undefined;

    const cards = Array.from(root.querySelectorAll('.mermaid-diagram-card'));
    if (cards.length === 0) return undefined;

    let isCancelled = false;
    const renderedCards = new WeakSet();

    const renderCard = async (card, idx) => {
      if (isCancelled || renderedCards.has(card)) return;
      const rawDiv = card.querySelector('.mermaid-raw');
      const renderArea = card.querySelector('.mermaid-render-area');
      if (!rawDiv || !renderArea) return;
      if (renderArea.dataset.mermaidDone === '1') {
        renderedCards.add(card);
        return;
      }

      renderedCards.add(card);
      const rawCode = decodeURIComponent(rawDiv.textContent || '');

      // Instant path when SVG is already cached
      const cachedSvg = getCachedMermaidSvg(rawCode);
      if (cachedSvg) {
        renderArea.innerHTML = cachedSvg;
        renderArea.dataset.mermaidDone = '1';
        return;
      }

      const uniqueId = `${idPrefix}-${Date.now()}-${idx}-${Math.random().toString(36).slice(2, 6)}`;
      try {
        const { svg, bindFunctions } = await renderMermaidSafe(uniqueId, rawCode);
        if (!isCancelled && renderArea && renderArea.isConnected) {
          renderArea.innerHTML = svg;
          renderArea.dataset.mermaidDone = '1';
          if (bindFunctions) bindFunctions(renderArea);
        }
      } catch (err) {
        console.error('Mermaid render error:', err);
        if (!isCancelled && renderArea && renderArea.isConnected) {
          renderMermaidErrorInto(renderArea, err, rawCode);
          renderArea.dataset.mermaidDone = 'error';
        }
      }
    };

    // Hydrate cached diagrams immediately; use IntersectionObserver for uncached ones
    // so pages with many diagrams stay silky smooth.
    const pendingCards = [];
    cards.forEach((card, idx) => {
      const rawDiv = card.querySelector('.mermaid-raw');
      const renderArea = card.querySelector('.mermaid-render-area');
      if (!rawDiv || !renderArea) return;
      const rawCode = decodeURIComponent(rawDiv.textContent || '');
      const cachedSvg = getCachedMermaidSvg(rawCode);
      if (cachedSvg) {
        renderArea.innerHTML = cachedSvg;
        renderArea.dataset.mermaidDone = '1';
        renderedCards.add(card);
      } else {
        pendingCards.push({ card, idx });
      }
    });

    if (pendingCards.length === 0) return undefined;

    if (typeof IntersectionObserver === 'undefined' || pendingCards.length <= 2) {
      pendingCards.forEach(({ card, idx }) => {
        renderCard(card, idx);
      });
      return () => { isCancelled = true; };
    }

    const observer = new IntersectionObserver(
      (entries) => {
        for (const entry of entries) {
          if (!entry.isIntersecting) continue;
          const target = entry.target;
          const idx = Number(target.dataset.idx || 0);
          observer.unobserve(target);
          renderCard(target, idx);
        }
      },
      { rootMargin: '420px 0px' }
    );

    pendingCards.forEach(({ card }) => observer.observe(card));

    return () => {
      isCancelled = true;
      observer.disconnect();
    };
  }, [html, mermaidEnabled, idPrefix]);

  return (
    <div
      ref={internalRef}
      className={className}
      onClick={onClick ? stableOnClick : undefined}
      dangerouslySetInnerHTML={htmlMarkup}
    />
  );
}));

export default MarkdownMermaidView;
