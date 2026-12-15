import React, { useMemo } from 'react';
import EChartBox from '../common/EChartBox';
import './Dashboard.css';

const COLOR_MAP = {
  Unit: '#f21a4e',
  Land: '#f59e0b',
  Building: '#22c55e',
};

export default function PropertyTypeChart({ data = [], theme = 'dark' }) {
  const totalDeals = useMemo(
    () => (data || []).reduce((acc, item) => acc + (item.count || 0), 0),
    [data]
  );

  const option = useMemo(() => {
    if (!data || data.length === 0) return null;

    const isDark = theme === 'dark';
    const textPrimary = isDark ? '#f5f5f5' : '#111111';
    const textMuted = isDark ? '#a1a1aa' : '#52525b';
    const tooltipBg = isDark ? '#171717' : '#ffffff';
    const tooltipBorder = isDark ? 'rgba(255,255,255,0.18)' : 'rgba(17,17,17,0.15)';
    const borderCol = isDark ? '#171717' : '#ffffff';

    return {
      backgroundColor: 'transparent',
      tooltip: {
        trigger: 'item',
        backgroundColor: tooltipBg,
        borderColor: tooltipBorder,
        borderWidth: 1,
        textStyle: { color: textPrimary, fontFamily: 'Inter, sans-serif', fontSize: 12 },
        formatter: (p) =>
          `<strong>${p.name}</strong><br/>${Number(p.value).toLocaleString()} deals (${p.percent}%)`,
      },
      series: [
        {
          name: 'Property Mix',
          type: 'pie',
          radius: ['56%', '82%'],
          center: ['50%', '50%'],
          avoidLabelOverlap: true,
          itemStyle: {
            borderRadius: 6,
            borderColor: borderCol,
            borderWidth: 3,
          },
          label: {
            show: true,
            position: 'center',
            formatter: () =>
              `{total|${totalDeals >= 1000 ? `${(totalDeals / 1000).toFixed(1)}k` : totalDeals}}\n{lbl|TOTAL DEALS}`,
            rich: {
              total: {
                fontSize: 22,
                fontWeight: 800,
                color: textPrimary,
                fontFamily: 'Inter, sans-serif',
                lineHeight: 28,
              },
              lbl: {
                fontSize: 10,
                fontWeight: 600,
                color: textMuted,
                fontFamily: 'JetBrains Mono, monospace',
              },
            },
          },
          emphasis: {
            scale: true,
            scaleSize: 6,
          },
          data: data.map((item) => ({
            name: item.property_type,
            value: item.count,
            itemStyle: {
              color: COLOR_MAP[item.property_type] || '#6366f1',
            },
          })),
        },
      ],
      animationDuration: 650,
    };
  }, [data, theme, totalDeals]);

  if (!data || data.length === 0) {
    return <div className="chart-empty">No property type data available.</div>;
  }

  return (
    <div className="chart-container">
      <div className="chart-header">
        <div className="chart-header-titles">
          <h4>Property Classification Mix</h4>
          <span className="chart-subnote">Apache ECharts • Interactive asset donut</span>
        </div>
        <span className="chart-badge">Volume Share</span>
      </div>

      <EChartBox option={option} height={225} />

      <div className="prop-breakdown-pills">
        {data.map((item) => {
          const color = COLOR_MAP[item.property_type] || '#6366f1';
          return (
            <div key={item.property_type} className="prop-mini-stat">
              <div className="prop-mini-head">
                <span className="color-dot" style={{ backgroundColor: color }} />
                <span>{item.property_type}</span>
              </div>
              <div className="prop-mini-num tabular-nums">
                {item.count.toLocaleString()} ({item.percentage}%)
              </div>
            </div>
          );
        })}
      </div>
    </div>
  );
}
