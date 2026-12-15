import { useEffect, useRef, useState } from 'react';

/**
 * Smooth scroll-linked parallax offset hook using requestAnimationFrame.
 * Returns a ref to attach to the outer container and an inline style for the parallax layer.
 */
export function useParallax(speed = 0.08, maxOffset = 28) {
  const ref = useRef(null);
  const [offset, setOffset] = useState(0);

  useEffect(() => {
    if (
      typeof window === 'undefined' ||
      window.matchMedia?.('(prefers-reduced-motion: reduce)').matches
    ) {
      return undefined;
    }

    let rafId = null;

    const update = () => {
      rafId = null;
      const el = ref.current;
      if (!el) return;
      const rect = el.getBoundingClientRect();
      const viewportCenter = window.innerHeight / 2;
      const elementCenter = rect.top + rect.height / 2;
      const delta = (elementCenter - viewportCenter) * speed;
      const clamped = Math.max(-maxOffset, Math.min(maxOffset, delta));
      setOffset(Number(clamped.toFixed(2)));
    };

    const onScroll = () => {
      if (rafId === null) {
        rafId = window.requestAnimationFrame(update);
      }
    };

    update();
    window.addEventListener('scroll', onScroll, { passive: true });
    window.addEventListener('resize', onScroll, { passive: true });

    return () => {
      window.removeEventListener('scroll', onScroll);
      window.removeEventListener('resize', onScroll);
      if (rafId !== null) window.cancelAnimationFrame(rafId);
    };
  }, [speed, maxOffset]);

  return {
    ref,
    style: { transform: `translate3d(0px, ${offset}px, 0px)` },
  };
}

/**
 * IntersectionObserver scroll-reveal hook.
 */
export function useScrollReveal(threshold = 0.08) {
  const ref = useRef(null);
  const [visible, setVisible] = useState(false);

  useEffect(() => {
    const el = ref.current;
    if (!el || typeof IntersectionObserver === 'undefined') {
      setVisible(true);
      return undefined;
    }

    const observer = new IntersectionObserver(
      ([entry]) => {
        if (entry.isIntersecting) {
          setVisible(true);
          observer.disconnect();
        }
      },
      { threshold, rootMargin: '0px 0px -30px 0px' }
    );

    observer.observe(el);
    return () => observer.disconnect();
  }, [threshold]);

  return { ref, visible };
}

/**
 * Toggle dark/light theme with the portfolio View Transitions curtain wipe when supported.
 */
export function toggleThemeWithTransition(setTheme) {
  const apply = () => {
    setTheme((prev) => (prev === 'dark' ? 'light' : 'dark'));
  };

  if (
    typeof document !== 'undefined' &&
    typeof document.startViewTransition === 'function' &&
    !window.matchMedia?.('(prefers-reduced-motion: reduce)').matches
  ) {
    document.startViewTransition(apply);
  } else {
    apply();
  }
}
