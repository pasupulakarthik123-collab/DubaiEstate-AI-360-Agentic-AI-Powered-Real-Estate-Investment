import React, { useEffect, useState } from 'react';
import { getSummary } from '../../services/api';
import KpiCard from './KpiCard';
import MonthlyChart from './MonthlyChart';
import PropertyTypeChart from './PropertyTypeChart';
import TopAreasTable from './TopAreasTable';
import HeroGridCanvas from './HeroGridCanvas';
import { useParallax, useScrollReveal } from '../../hooks/useMotion';
import {
  ArrowRightIcon,
  LayersIcon,
  CurrencyIcon,
  TrendUpIcon,
  MapPinIcon,
  AlertTriangleIcon,
  RefreshIcon,
} from '../common/Icons';
import './Dashboard.css';

export default function DashboardView({ theme = 'dark', onNavigateToTransactions }) {
  const [summary, setSummary] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  const heroParallax = useParallax(-0.07, 24);
  const kpiParallax = useParallax(0.05, 18);
  const chartsParallax = useParallax(-0.04, 18);
  const areasParallax = useParallax(0.04, 18);

  const kpiReveal = useScrollReveal(0.06);
  const chartsReveal = useScrollReveal(0.06);
  const areasReveal = useScrollReveal(0.06);

  const loadData = async () => {
    try {
      setLoading(true);
      setError(null);
      const res = await getSummary();
      setSummary(res);
    } catch (err) {
      setError(err.message || 'Failed to connect to backend service.');
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    loadData();
  }, []);

  const formatCurrencyAED = (amount) => {
    if (!amount && amount !== 0) return 'AED 0.00';
    if (amount >= 1e9) {
      return `AED ${(amount / 1e9).toFixed(2)}B`;
    }
    if (amount >= 1e6) {
      return `AED ${(amount / 1e6).toFixed(2)}M`;
    }
    return `AED ${amount.toLocaleString(undefined, {
      minimumFractionDigits: 2,
      maximumFractionDigits: 2,
    })}`;
  };

  if (loading) {
    return (
      <div className="dashboard-skeleton-wrap" aria-busy="true" aria-label="Loading dashboard">
        <div className="skeleton-card" style={{ height: '240px' }}>
          <div className="skeleton-block" style={{ width: '210px', height: '20px' }} />
          <div className="skeleton-block" style={{ width: '62%', height: '64px' }} />
          <div className="skeleton-block" style={{ width: '48%', height: '18px' }} />
        </div>
        <div className="dashboard-skeleton-grid">
          {[1, 2, 3, 4].map((item) => (
            <div key={item} className="skeleton-card">
              <div className="skeleton-block" style={{ width: '55%', height: '16px' }} />
              <div className="skeleton-block" style={{ width: '75%', height: '38px' }} />
              <div className="skeleton-block" style={{ width: '50%', height: '14px' }} />
            </div>
          ))}
        </div>
        <div className="charts-grid">
          <div className="skeleton-card" style={{ height: '340px' }} />
          <div className="skeleton-card" style={{ height: '340px' }} />
        </div>
      </div>
    );
  }

  if (error) {
    return (
      <div className="dashboard-error">
        <div className="error-icon-wrap">
          <AlertTriangleIcon size={28} />
        </div>
        <h3>Unable to load dashboard intelligence</h3>
        <p className="error-message">{error}</p>
        <button type="button" className="btn-lip-light" onClick={loadData}>
          <RefreshIcon size={15} />
          <span>Retry Connection</span>
        </button>
      </div>
    );
  }

  return (
    <div className="dashboard-view">
      {/* Band 1: Editorial Architectural Hero with Interactive Grid Canvas */}
      <section id="home" className="hero-band">
        <HeroGridCanvas theme={theme} />

        <div className="hero-inner">
          <div className="hero-left">
            <span className="section-eyebrow">
              <span className="section-eyebrow-dot" />
              <span>DLD 2026 Market Intelligence • Week 3 Day 15</span>
            </span>

            <h2 className="hero-display-title">
              DUBAIESTATE
              <span className="hero-display-accent">Intelligence 360.</span>
            </h2>

            <p className="hero-lead">
              Executive market telemetry, community benchmarks, and deterministic
              transaction analytics across 134,185 verified Dubai Land Department
              sales records.
            </p>

            <div className="hero-cta-row">
              {onNavigateToTransactions && (
                <button
                  type="button"
                  className="btn-lip-light"
                  onClick={() => onNavigateToTransactions('')}
                >
                  <span>Explore Transactions</span>
                  <ArrowRightIcon size={15} />
                </button>
              )}
              <a href="#echarts-analytics" className="btn-lip-dark">
                <span>View ECharts Analytics</span>
              </a>
            </div>
          </div>

          <div ref={heroParallax.ref}>
            <div
              className="hero-perspective-card parallax-layer"
              style={heroParallax.style}
            >
              <span className="section-eyebrow">
                <span className="section-eyebrow-dot" />
                <span>Verified Snapshot</span>
              </span>
              <p className="hero-quote">
                &ldquo;Grounded in real transactions, built for clarity and precision.&rdquo;
              </p>
              <div className="hero-stats-grid">
                <div className="hero-stat-box">
                  <span className="hero-stat-label">Coverage</span>
                  <span className="hero-stat-val tabular-nums">Jan – Oct 2026</span>
                </div>
                <div className="hero-stat-box">
                  <span className="hero-stat-label">Average Deal</span>
                  <span className="hero-stat-val tabular-nums">
                    {formatCurrencyAED(summary?.average_value_aed)}
                  </span>
                </div>
                <div className="hero-stat-box">
                  <span className="hero-stat-label">Verified Volume</span>
                  <span className="hero-stat-val tabular-nums">
                    {formatCurrencyAED(summary?.total_value_aed)}
                  </span>
                </div>
                <div className="hero-stat-box">
                  <span className="hero-stat-label">Asset Classes</span>
                  <span className="hero-stat-val tabular-nums">
                    {summary?.distinct_property_types || 3} Types
                  </span>
                </div>
              </div>
            </div>
          </div>
        </div>
      </section>

      {/* Band 2: KPI Telemetry (Alternating Surface + Parallax + Reveal) */}
      <section id="kpi-telemetry" className="band-secondary">
        <div
          ref={(node) => {
            kpiParallax.ref.current = node;
            kpiReveal.ref.current = node;
          }}
          className={`band-inner reveal-block ${kpiReveal.visible ? 'is-visible' : ''}`}
        >
          <div className="section-header-row">
            <div>
              <span className="section-eyebrow">
                <span className="section-eyebrow-dot" />
                <span>Telemetry &amp; Benchmarks</span>
              </span>
              <h3 className="section-heading">Core Platform KPIs.</h3>
              <p className="section-subcopy">
                Deterministic aggregates calculated across the full verified 2026
                sales dataset.
              </p>
            </div>
            {onNavigateToTransactions && (
              <button
                type="button"
                className="editorial-sweep"
                onClick={() => onNavigateToTransactions('')}
              >
                <span>Open Full Explorer</span>
                <ArrowRightIcon size={14} />
              </button>
            )}
          </div>

          <div className="kpi-grid parallax-layer" style={kpiParallax.style}>
            <KpiCard
              title="Total Transactions"
              value={summary?.total_transactions?.toLocaleString() || '0'}
              subtitle="Verified 2026 sales records"
              badgeText="Official CSV"
              badgeType="success"
              icon={<LayersIcon size={18} />}
            />
            <KpiCard
              title="Total Transaction Value"
              value={formatCurrencyAED(summary?.total_value_aed)}
              subtitle="Cumulative consideration volume"
              badgeText="AED Volume"
              badgeType="info"
              icon={<CurrencyIcon size={18} />}
            />
            <KpiCard
              title="Median Transaction Value"
              value={formatCurrencyAED(summary?.median_value_aed)}
              subtitle="Robust market midpoint benchmark"
              badgeText="Midpoint"
              badgeType="accent"
              icon={<TrendUpIcon size={18} />}
            />
            <KpiCard
              title="Distinct Communities"
              value={summary?.distinct_areas?.toLocaleString() || '0'}
              subtitle="Active Dubai sub-markets tracked"
              badgeText="Geography"
              badgeType="success"
              icon={<MapPinIcon size={18} />}
            />
          </div>
        </div>
      </section>

      {/* Band 3: Apache ECharts Analytics */}
      <section id="echarts-analytics" className="band-primary">
        <div
          ref={(node) => {
            chartsParallax.ref.current = node;
            chartsReveal.ref.current = node;
          }}
          className={`band-inner reveal-block ${chartsReveal.visible ? 'is-visible' : ''}`}
        >
          <div className="section-header-row">
            <div>
              <span className="section-eyebrow">
                <span className="section-eyebrow-dot" />
                <span>Visual Analytics Engine</span>
              </span>
              <h3 className="section-heading">Monthly Velocity &amp; Asset Mix.</h3>
              <p className="section-subcopy">
                Interactive Apache ECharts visualizations with dual-axis volume
                tracking and asset class breakdowns.
              </p>
            </div>
          </div>

          <div className="charts-grid parallax-layer" style={chartsParallax.style}>
            <MonthlyChart data={summary?.monthly_activity} theme={theme} />
            <PropertyTypeChart data={summary?.property_type_breakdown} theme={theme} />
          </div>
        </div>
      </section>

      {/* Band 4: Top Communities ECharts + Clickable Leaderboard */}
      <section id="top-communities" className="band-secondary">
        <div
          ref={(node) => {
            areasParallax.ref.current = node;
            areasReveal.ref.current = node;
          }}
          className={`band-inner reveal-block ${areasReveal.visible ? 'is-visible' : ''}`}
        >
          <div className="section-header-row">
            <div>
              <span className="section-eyebrow">
                <span className="section-eyebrow-dot" />
                <span>Geographic Leaderboard</span>
              </span>
              <h3 className="section-heading">High-Volume Communities.</h3>
              <p className="section-subcopy">
                Top 10 Dubai communities ranked by verified transaction count and total
                AED volume.
              </p>
            </div>
          </div>

          <div className="parallax-layer" style={areasParallax.style}>
            <TopAreasTable
              data={summary?.top_areas}
              theme={theme}
              onSelectArea={onNavigateToTransactions}
            />
          </div>
        </div>
      </section>
    </div>
  );
}
