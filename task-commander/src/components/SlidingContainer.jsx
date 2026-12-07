import { useRef, useState, useLayoutEffect, useEffect, useCallback } from 'react';

/**
 * Reusable spring-gliding active indicator container.
 * Measures the active child (`activeSelector`) inside the container padding-box
 * and smoothly translates/resizes a GPU-accelerated indicator pill behind it.
 */
export default function SlidingContainer({
  as = 'div',
  activeKey,
  activeSelector = '.active',
  indicatorClassName = 'sliding-pill-indicator',
  className = '',
  style,
  deps = [],
  children,
  ...rest
}) {
  const Component = as;
  const containerRef = useRef(null);

  const [rect, setRect] = useState({
    x: 0,
    y: 0,
    width: 0,
    height: 0,
    visible: false,
  });
  const [animated, setAnimated] = useState(false);

  const measure = useCallback(() => {
    const container = containerRef.current;
    if (!container) return;

    const activeEl = container.querySelector(activeSelector);
    if (!activeEl) {
      setRect((prev) => (prev.visible ? { ...prev, visible: false } : prev));
      return;
    }

    const cBox = container.getBoundingClientRect();
    const aBox = activeEl.getBoundingClientRect();
    if (aBox.width === 0 && aBox.height === 0) return;

    // Compensate for any parent CSS transform: scale(...) animation (e.g. modalPop)
    const scaleX = container.offsetWidth > 0 ? cBox.width / container.offsetWidth : 1;
    const scaleY = container.offsetHeight > 0 ? cBox.height / container.offsetHeight : 1;
    const safeScaleX = scaleX > 0.1 ? scaleX : 1;
    const safeScaleY = scaleY > 0.1 ? scaleY : 1;

    const x = (aBox.left - cBox.left) / safeScaleX - container.clientLeft + container.scrollLeft;
    const y = (aBox.top - cBox.top) / safeScaleY - container.clientTop + container.scrollTop;
    const width = aBox.width / safeScaleX;
    const height = aBox.height / safeScaleY;

    setRect((prev) => {
      if (
        prev.visible &&
        Math.abs(prev.x - x) < 0.5 &&
        Math.abs(prev.y - y) < 0.5 &&
        Math.abs(prev.width - width) < 0.5 &&
        Math.abs(prev.height - height) < 0.5
      ) {
        return prev;
      }
      return { x, y, width, height, visible: true };
    });
  }, [activeSelector]);

  const depsSignature = deps.map((d) => String(d)).join('|');
  const prevDepsRef = useRef(depsSignature);

  useLayoutEffect(() => {
    measure();
    // Only schedule follow-up measurements when layout deps (e.g. sidebar collapse width transition) change
    if (prevDepsRef.current === depsSignature) return undefined;
    prevDepsRef.current = depsSignature;
    const t1 = window.setTimeout(measure, 220);
    return () => {
      window.clearTimeout(t1);
    };
  }, [activeKey, depsSignature, measure]);

  // Enable CSS gliding transition only AFTER the initial position has painted
  // (StrictMode-safe: never latches a ref before rAF commits)
  useEffect(() => {
    if (!rect.visible || animated) return undefined;
    let raf1 = 0;
    let raf2 = 0;
    raf1 = requestAnimationFrame(() => {
      raf2 = requestAnimationFrame(() => {
        setAnimated(true);
      });
    });
    return () => {
      cancelAnimationFrame(raf1);
      cancelAnimationFrame(raf2);
    };
  }, [rect.visible, animated]);

  useEffect(() => {
    const container = containerRef.current;
    if (!container) return undefined;

    let rafId = 0;
    const scheduleMeasure = () => {
      if (rafId) return;
      rafId = window.requestAnimationFrame(() => {
        rafId = 0;
        measure();
      });
    };

    let ro = null;
    if (typeof ResizeObserver !== 'undefined') {
      ro = new ResizeObserver(scheduleMeasure);
      ro.observe(container);
      const activeEl = container.querySelector(activeSelector);
      if (activeEl) ro.observe(activeEl);
    }

    window.addEventListener('resize', scheduleMeasure, { passive: true });

    if (document.fonts && document.fonts.status !== 'loaded') {
      document.fonts.ready.then(scheduleMeasure).catch(() => {});
    }

    return () => {
      if (rafId) window.cancelAnimationFrame(rafId);
      if (ro) ro.disconnect();
      window.removeEventListener('resize', scheduleMeasure);
    };
  }, [activeKey, activeSelector, depsSignature, measure]);

  const isAnimated = animated && rect.visible;

  return (
    <Component
      ref={containerRef}
      className={`has-sliding-indicator ${className}`.trim()}
      style={style}
      {...rest}
    >
      <span
        aria-hidden="true"
        className={`${indicatorClassName} ${isAnimated ? 'is-animated' : ''} ${rect.visible ? 'is-visible' : ''}`.trim()}
        style={{
          transform: `translate3d(${rect.x}px, ${rect.y}px, 0)`,
          width: `${rect.width}px`,
          height: `${rect.height}px`,
        }}
      />
      {children}
    </Component>
  );
}
