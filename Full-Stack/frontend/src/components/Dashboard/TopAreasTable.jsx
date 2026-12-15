import React, { useMemo, useState } from 'react';
import * as echarts from 'echarts';
import EChartBox from '../common/EChartBox';
import './Dashboard.css';

export default function TopAreasTable({ data = [], theme = 'dark', onSelectArea }) {
  const [viewMode, setViewMode] = useState('split'); // 'split' | 'table' | 'chart'

  const maxCount = useMemo(
    () => Math.max(...(data || []).map((item) => item.count || 0), 1),
    [data]
  );

  const option = useMemo(() => {
    if (!data || data.length === 0) return null;
    const reversed = [...data].reverse();
    const isDark = theme === 'dark';
    const textColor = isDark ? '#a1a1aa' : '#52525b';
    const textPrimary = isDark ? '#f5f5f5' : '#111111';
    const gridColor = isDark ? 'rgba(255,255,255,0.08)' : 'rgba(17,17,17,0.08)';
    const tooltipBg = isDark ? '#171717' : '#ffffff';
    const tooltipBorder = isDark ? 'rgba(255,255,255,0.18)' : 'rgba(17,17,17,0.15)';
    const accent = isDark ? '#f21a4e' : '#df1344';

    return {
      backgroundColor: 'transparent',
      tooltip: {
        trigger: 'axis',
        axisPointer: { type: 'shadow' },
        backgroundColor: tooltipBg,
        borderColor: tooltipBorder,
        borderWidth: 1,
        textStyle: { color: textPrimary, fontFamily: 'Inter, sans-serif', fontSize: 12 },
        formatter: (params) => {
          const idx = params?.[0]?.dataIndex ?? 0;
          const row = reversed[idx];
          if (!row) return '';
          return `
            <div style="font-weight:700;margin-bottom:4px;">${row.area}</div>
            <div>Transactions: <strong>${row.count.toLocaleString()}</strong></div>
            <div>Total Volume: <strong>AED ${(row.total_value_aed / 1e9).toFixed(2)}B</strong></div>
            <div>Median Deal: <strong>AED ${(row.median_value_aed / 1e6).toFixed(2)}M</strong></div>
            <div style="color:${accent};font-size:11px;margin-top:4px;">Click bar to explore community &rarr;</div>
          `;
        },
      },
      grid: {
        top: 12,
        left: 16,
        right: 28,
        bottom: 18,
        containLabel: true,
      },
      xAxis: {
        type: 'value',
        axisLabel: {
          color: textColor,
          fontSize: 11,
          formatter: (v) => (v >= 1000 ? `${(v / 1000).toFixed(1)}k` : v),
        },
        splitLine: { lineStyle: { color: gridColor, type: 'dashed' } },
      },
      yAxis: {
        type: 'category',
        data: reversed.map((r) => r.area),
        axisLabel: {
          color: textPrimary,
          fontSize: 11,
          fontWeight: 600,
          width: 155,
          overflow: 'truncate',
        },
        axisLine: { lineStyle: { color: gridColor } },
      },
      series: [
        {
          name: 'Transactions',
          type: 'bar',
          barMaxWidth: 20,
          data: reversed.map((r, i) => ({
            value: r.count,
            areaName: r.area,
            itemStyle: {
              borderRadius: [0, 6, 6, 0],
              color:
                i >= reversed.length - 3
                  ? new echarts.graphic.LinearGradient(0, 0, 1, 0, [
                      { offset: 0, color: isDark ? '#9f1239' : '#be123c' },
                      { offset: 1, color: accent },
                    ])
                  : new echarts.graphic.LinearGradient(0, 0, 1, 0, [
                      { offset: 0, color: isDark ? '#27272a' : '#71717a' },
                      { offset: 1, color: isDark ? '#52525b' : '#3f3f46' },
                    ]),
            },
          })),
        },
      ],
      animationDuration: 650,
    };
  }, [data, theme]);

  if (!data || data.length === 0) {
    return <div className="chart-empty">No community ranking data available.</div>;
  }

  const formatAED = (num) => {
    if (num >= 1e9) return `${(num / 1e9).toFixed(2)}B`;
    if (num >= 1e6) return `${(num / 1e6).toFixed(2)}M`;
    return num.toLocaleString();
  };

  return (
    <div className="top-areas-container">
      <div className="chart-header">
        <div className="chart-header-titles">
          <h4>Top 10 High-Volume Communities</h4>
          <span className="chart-subnote">
            Click any bar or community row to open Transaction Explorer pre-filtered
          </span>
        </div>
        <div className="chart-header-actions">
          <div className="chart-mode-toggle" role="group" aria-label="Leaderboard display mode">
            <button
              type="button"
              className={`chart-mode-btn ${viewMode === 'split' ? 'active' : ''}`}
              onClick={() => setViewMode('split')}
            >
              Both
            </button>
            <button
              type="button"
              className={`chart-mode-btn ${viewMode === 'chart' ? 'active' : ''}`}
              onClick={() => setViewMode('chart')}
            >
              ECharts
            </button>
            <button
              type="button"
              className={`chart-mode-btn ${viewMode === 'table' ? 'active' : ''}`}
              onClick={() => setViewMode('table')}
            >
              Table
            </button>
          </div>
        </div>
      </div>

      {(viewMode === 'split' || viewMode === 'chart') && (
        <div style={{ marginBottom: viewMode === 'split' ? '1.5rem' : 0 }}>
          <EChartBox
            option={option}
            height={330}
            onChartClick={(params) => {
              const areaName = params?.data?.areaName || params?.name;
              if (areaName && onSelectArea) {
                onSelectArea(areaName);
              }
            }}
          />
        </div>
      )}

      {(viewMode === 'split' || viewMode === 'table') && (
        <div className="table-wrapper">
          <table className="mini-table">
            <thead>
              <tr>
                <th>Rank</th>
                <th>Community / Area</th>
                <th>Transactions</th>
                <th>Total Value (AED)</th>
                <th>Median Value (AED)</th>
                <th aria-label="Action" />
              </tr>
            </thead>
            <tbody>
              {data.map((item, idx) => {
                const sharePct = Math.round((item.count / maxCount) * 100);
                return (
                  <tr
                    key={item.area}
                    className={`mini-table-row ${onSelectArea ? 'mini-table-row-clickable' : ''}`}
                    onClick={() => onSelectArea && onSelectArea(item.area)}
                  >
                    <td>
                      <span className={`rank-pill rank-${idx + 1}`}>#{idx + 1}</span>
                    </td>
                    <td className="area-name">{item.area}</td>
                    <td>
                      <div className="volume-cell">
                        <span className="tabular-nums">{item.count.toLocaleString()}</span>
                        <div className="inline-bar-track">
                          <div className="inline-bar-fill" style={{ width: `${sharePct}%` }} />
                        </div>
                      </div>
                    </td>
                    <td className="tabular-nums">AED {formatAED(item.total_value_aed)}</td>
                    <td className="tabular-nums">AED {formatAED(item.median_value_aed)}</td>
                    <td>
                      {onSelectArea && (
                        <span className="area-explore-hint">Explore &rarr;</span>
                      )}
                    </td>
                  </tr>
                );
              })}
            </tbody>
          </table>
        </div>
      )}
    </div>
  );
}
