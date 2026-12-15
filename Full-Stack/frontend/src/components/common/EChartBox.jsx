import React, { useEffect, useRef } from 'react';
import * as echarts from 'echarts';

/**
 * Responsive Apache ECharts wrapper with ResizeObserver and click event support.
 */
export default function EChartBox({
  option,
  height = 310,
  onChartClick,
  className = '',
}) {
  const containerRef = useRef(null);
  const chartRef = useRef(null);

  useEffect(() => {
    const el = containerRef.current;
    if (!el) return undefined;

    const instance = echarts.init(el, undefined, { renderer: 'canvas' });
    chartRef.current = instance;

    let observer = null;
    if (typeof ResizeObserver !== 'undefined') {
      observer = new ResizeObserver(() => {
        instance.resize();
      });
      observer.observe(el);
    }

    const handleWindowResize = () => instance.resize();
    window.addEventListener('resize', handleWindowResize);

    return () => {
      window.removeEventListener('resize', handleWindowResize);
      if (observer) observer.disconnect();
      instance.dispose();
      chartRef.current = null;
    };
  }, []);

  useEffect(() => {
    const instance = chartRef.current;
    if (!instance || !option) return;
    instance.setOption(option, { notMerge: true, lazyUpdate: false });
  }, [option]);

  useEffect(() => {
    const instance = chartRef.current;
    if (!instance || !onChartClick) return undefined;
    instance.on('click', onChartClick);
    return () => {
      instance.off('click', onChartClick);
    };
  }, [onChartClick]);

  return (
    <div
      ref={containerRef}
      className={className}
      style={{ width: '100%', height: `${height}px` }}
    />
  );
}
