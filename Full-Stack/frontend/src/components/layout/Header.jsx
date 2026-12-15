import React from 'react';
import {
  DashboardIcon,
  TableIcon,
  SunIcon,
  MoonIcon,
} from '../common/Icons';

export default function Header({
  activeTab,
  onTabChange,
  backendHealthy,
  theme = 'dark',
  onToggleTheme,
}) {
  return (
    <div className="floating-nav-wrap">
      <header className="app-header">
        <div className="header-left">
          <div
            className="header-brand"
            onClick={() => onTabChange && onTabChange('dashboard')}
            onKeyDown={(e) => {
              if (e.key === 'Enter' || e.key === ' ') {
                e.preventDefault();
                onTabChange && onTabChange('dashboard');
              }
            }}
            role="button"
            tabIndex={0}
          >
            <div className="brand-monogram">DE</div>
            <h1 className="brand-title">
              DubaiEstate <span className="brand-title-accent">AI 360</span>
            </h1>
          </div>

          {onTabChange && (
            <nav className="header-nav" aria-label="Primary sections">
              <button
                type="button"
                className={`nav-tab ${activeTab === 'dashboard' ? 'nav-tab-active' : ''}`}
                onClick={() => onTabChange('dashboard')}
              >
                <DashboardIcon size={14} />
                <span>Dashboard</span>
              </button>
              <button
                type="button"
                className={`nav-tab ${activeTab === 'transactions' ? 'nav-tab-active' : ''}`}
                onClick={() => onTabChange('transactions')}
              >
                <TableIcon size={14} />
                <span>Explorer</span>
              </button>
            </nav>
          )}
        </div>

        <div className="header-meta">
          <span className={`nav-status-pill ${backendHealthy ? 'live' : ''}`}>
            <span className="nav-status-dot" />
            <span>{backendHealthy ? 'API Live' : 'Connecting'}</span>
          </span>
          <span className="nav-day-pill">W3 • D15</span>
          {onToggleTheme && (
            <button
              type="button"
              className="theme-toggle-btn"
              onClick={onToggleTheme}
              title={theme === 'dark' ? 'Switch to Light Mode' : 'Switch to Dark Mode'}
              aria-label={theme === 'dark' ? 'Switch to Light Mode' : 'Switch to Dark Mode'}
            >
              {theme === 'dark' ? <SunIcon size={15} /> : <MoonIcon size={15} />}
            </button>
          )}
        </div>
      </header>
    </div>
  );
}
