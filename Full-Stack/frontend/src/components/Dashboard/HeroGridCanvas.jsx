import React, { useEffect, useRef } from 'react';

/**
 * Interactive architectural square grid canvas behind the Hero section.
 */
export default function HeroGridCanvas({ theme = 'dark' }) {
  const canvasRef = useRef(null);
  const mouseRef = useRef({ x: -9999, y: -9999 });

  useEffect(() => {
    const canvas = canvasRef.current;
    if (!canvas) return undefined;
    const ctx = canvas.getContext('2d');
    if (!ctx) return undefined;

    let rafId = null;
    const cellSize = 64;

    const resize = () => {
      const parent = canvas.parentElement;
      if (!parent) return;
      const dpr = Math.min(window.devicePixelRatio || 1, 2);
      const w = parent.clientWidth;
      const h = parent.clientHeight;
      canvas.width = w * dpr;
      canvas.height = h * dpr;
      canvas.style.width = `${w}px`;
      canvas.style.height = `${h}px`;
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    };

    const draw = () => {
      rafId = null;
      const w = canvas.clientWidth;
      const h = canvas.clientHeight;
      ctx.clearRect(0, 0, w, h);

      const lineColor =
        theme === 'dark' ? 'rgba(255, 255, 255, 0.045)' : 'rgba(17, 17, 17, 0.055)';
      const accentRgb = theme === 'dark' ? '242, 26, 78' : '223, 19, 68';

      const mx = mouseRef.current.x;
      const my = mouseRef.current.y;

      // Subtle cursor cell glow
      if (mx > -1000 && my > -1000) {
        const col = Math.floor(mx / cellSize);
        const row = Math.floor(my / cellSize);
        for (let dx = -1; dx <= 1; dx += 1) {
          for (let dy = -1; dy <= 1; dy += 1) {
            const dist = Math.abs(dx) + Math.abs(dy);
            const alpha = dist === 0 ? 0.12 : dist === 1 ? 0.05 : 0.02;
            ctx.fillStyle = `rgba(${accentRgb}, ${alpha})`;
            ctx.fillRect((col + dx) * cellSize, (row + dy) * cellSize, cellSize, cellSize);
          }
        }
      }

      ctx.strokeStyle = lineColor;
      ctx.lineWidth = 1;
      ctx.beginPath();
      for (let x = 0; x <= w; x += cellSize) {
        ctx.moveTo(x + 0.5, 0);
        ctx.lineTo(x + 0.5, h);
      }
      for (let y = 0; y <= h; y += cellSize) {
        ctx.moveTo(0, y + 0.5);
        ctx.lineTo(w, y + 0.5);
      }
      ctx.stroke();
    };

    const scheduleDraw = () => {
      if (rafId === null) {
        rafId = window.requestAnimationFrame(draw);
      }
    };

    const handleMouseMove = (e) => {
      const rect = canvas.getBoundingClientRect();
      mouseRef.current = { x: e.clientX - rect.left, y: e.clientY - rect.top };
      scheduleDraw();
    };

    const handleMouseLeave = () => {
      mouseRef.current = { x: -9999, y: -9999 };
      scheduleDraw();
    };

    resize();
    draw();

    const parent = canvas.parentElement;
    window.addEventListener('resize', () => {
      resize();
      scheduleDraw();
    });
    parent?.addEventListener('mousemove', handleMouseMove);
    parent?.addEventListener('mouseleave', handleMouseLeave);

    return () => {
      parent?.removeEventListener('mousemove', handleMouseMove);
      parent?.removeEventListener('mouseleave', handleMouseLeave);
      if (rafId !== null) window.cancelAnimationFrame(rafId);
    };
  }, [theme]);

  return (
    <canvas
      ref={canvasRef}
      aria-hidden="true"
      className="hero-grid-canvas"
    />
  );
}
