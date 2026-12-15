import React, { useMemo, useState } from 'react';
import * as echarts from 'echarts';
import EChartBox from '../common/EChartBox';
import './Dashboard.css';

export default function MonthlyChart({ data = [], theme = 'dark' }) {
  const [mode, setMode] = useState('combined'); // 'combined' | 'count' | 'value'

  const option = useMemo(() => {
    if (!data || data.length === 0) return null;

    const isDark = theme === 'dark';
    const textColor = isDark ? '#a1a1aa' : '#52525b';
    const gridColor = isDark ? 'rgba(255,255,255,0.08)' : 'rgba(17,17,17,0.08)';
    const tooltipBg = isDark ? '#171717' : '#ffffff';
    const tooltipBorder = isDark ? 'rgba(255,255,255,0.18)' : 'rgba(17,17,17,0.15)';
    const tooltipText = isDark ? '#f5f5f5' : '#111111';
    const accent = isDark ? '#f21a4e' : '#df1344';

    const months = data.map((d) => d.month);
    const counts = data.map((d) => d.count);
    const valuesB = data.map((d) => Number((d.total_value_aed / 1e9).toFixed(2)));
    const maxCount = Math.max(...counts, 1);

    const series = [];

    if (mode === 'combined' || mode === 'count') {
      series.push({
        name: 'Transactions',
        type: 'bar',
        yAxisIndex: 0,
        barMaxWidth: 34,
        data: data.map((d) => ({
          value: d.count,
          itemStyle: {
            borderRadius: [6, 6, 0, 0],
            opacity: d.month === '2026-10' ? 0.65 : 1,
            color:
              d.count === maxCount
                ? new echarts.graphic.LinearGradient(0, 0, 0, 1, [
                    { offset: 0, color: accent },
                    { offset: 1, color: isDark ? '#881337' : '#9f1239' },
                  ])
                : new echarts.graphic.LinearGradient(0, 0, 0, 1, [
                    { offset: 0, color: isDark ? '#3f3f46' : '#52525b' },
                    { offset: 1, color: isDark ? '#1f1f23' : '#27272a' },
                  ]),
          },
        })),
      });
    }

    if (mode === 'combined' || mode === 'value') {
      series.push({
        name: 'Volume (AED B)',
        type: mode === 'value' ? 'bar' : 'line',
        yAxisIndex: mode === 'combined' ? 1 : 0,
        smooth: 0.35,
        symbol: 'circle',
        symbolSize: 8,
        barMaxWidth: 34,
        data: valuesB,
        lineStyle: {
          width: 3,
          color: accent,
          shadowColor: isDark ? 'rgba(242, 26, 78, 0.45)' : 'rgba(223, 19, 68, 0.25)',
          shadowBlur: 12,
        },
        itemStyle: {
          color: accent,
          borderRadius: [6, 6, 0, 0],
        },
        areaStyle:
          mode === 'combined'
            ? {
                color: new echarts.graphic.LinearGradient(0, 0, 0, 1, [
                  { offset: 0, color: isDark ? 'rgba(242, 26, 78, 0.25)' : 'rgba(223, 19, 68, 0.16)' },
                  { offset: 1, color: 'rgba(242, 26, 78, 0.0)' },
                ]),
              }
            : undefined,
      });
    }

    const yAxis =
      mode === 'combined'
        ? [
            {
              type: 'value',
              name: 'Deals',
              nameTextStyle: { color: textColor, fontSize: 11 },
              axisLabel: {
                color: textColor,
                fontSize: 11,
                formatter: (v) => (v >= 1000 ? `${(v / 1000).toFixed(0)}k` : v),
              },
              splitLine: { lineStyle: { color: gridColor, type: 'dashed' } },
            },
            {
              type: 'value',
              name: 'AED B',
              nameTextStyle: { color: accent, fontSize: 11 },
              axisLabel: {
                color: textColor,
                fontSize: 11,
                formatter: (v) => `${v}B`,
              },
              splitLine: { show: false },
            },
          ]
        : [
            {
              type: 'value',
              axisLabel: {
                color: textColor,
                fontSize: 11,
                formatter: (v) =>
                  mode === 'value'
                    ? `${v}B`
                    : v >= 1000
                    ? `${(v / 1000).toFixed(0)}k`
                    : v,
              },
              splitLine: { lineStyle: { color: gridColor, type: 'dashed' } },
            },
          ];

    return {
      backgroundColor: 'transparent',
      tooltip: {
        trigger: 'axis',
        backgroundColor: tooltipBg,
        borderColor: tooltipBorder,
        borderWidth: 1,
        textStyle: { color: tooltipText, fontFamily: 'Inter, sans-serif', fontSize: 12 },
        formatter: (params) => {
          const idx = params?.[0]?.dataIndex ?? 0;
          const row = data[idx];
          if (!row) return '';
          const partialNote =
            row.month === '2026-10'
              ? '<div style="color:#fbbf24;font-size:11px;margin-top:4px;">Partial month (Oct 1–29)</div>'
              : '';
          return `
            <div style="font-weight:700;margin-bottom:4px;">${row.month}</div>
            <div>Transactions: <strong>${row.count.toLocaleString()}</strong></div>
            <div>Volume: <strong>AED ${(row.total_value_aed / 1e9).toFixed(2)}B</strong></div>
            ${partialNote}
          `;
        },
      },
      legend: {
        bottom: 0,
        textStyle: { color: textColor, fontSize: 11 },
      },
      grid: {
        top: 34,
        left: 46,
        right: mode === 'combined' ? 46 : 18,
        bottom: 48,
      },
      xAxis: {
        type: 'category',
        data: months,
        axisLine: { lineStyle: { color: gridColor } },
        axisLabel: {
          color: textColor,
          fontSize: 11,
          formatter: (m) => m.slice(5),
        },
      },
      yAxis,
      series,
      animationDuration: 650,
      animationEasing: 'cubicOut',
    };
  }, [data, mode, theme]);

  if (!data || data.length === 0) {
    return <div className="chart-empty">No monthly activity data available.</div>;
  }

  return (
    <div className="chart-container">
      <div className="chart-header">
        <div className="chart-header-titles">
          <h4>Monthly Transaction Telemetry (2026)</h4>
          <span className="chart-subnote">
            Apache ECharts • Peak month highlighted &bull; 2026-10 through Oct 29
          </span>
        </div>
        <div className="chart-header-actions">
          <div className="chart-mode-toggle" role="group" aria-label="Chart series mode">
            <button
              type="button"
              className={`chart-mode-btn ${mode === 'combined' ? 'active' : ''}`}
              onClick={() => setMode('combined')}
            >
              Dual
            </button>
            <button
              type="button"
              className={`chart-mode-btn ${mode === 'count' ? 'active' : ''}`}
              onClick={() => setMode('count')}
            >
              Deals
            </button>
            <button
              type="button"
              className={`chart-mode-btn ${mode === 'value' ? 'active' : ''}`}
              onClick={() => setMode('value')}
            >
              AED B
            </button>
          </div>
        </div>
      </div>

      <EChartBox option={option} height={310} />
    </div>
  );
}
