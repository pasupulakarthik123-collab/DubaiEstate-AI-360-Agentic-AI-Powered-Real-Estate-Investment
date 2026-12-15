import React, { useState, useEffect } from 'react';
import MainLayout from './components/layout/MainLayout';
import DashboardView from './components/Dashboard/DashboardView';
import TransactionsView from './components/Transactions/TransactionsView';
import { getHealth } from './services/api';
import { toggleThemeWithTransition } from './hooks/useMotion';
import { InfoIcon } from './components/common/Icons';
import './App.css';

export default function App() {
  const [activeTab, setActiveTab] = useState('dashboard');
  const [selectedAreaFilter, setSelectedAreaFilter] = useState('');
  const [backendHealthy, setBackendHealthy] = useState(false);
  const [theme, setTheme] = useState(() => {
    try {
      return localStorage.getItem('dubaiestate-theme-v2') || 'dark';
    } catch {
      return 'dark';
    }
  });

  useEffect(() => {
    document.documentElement.dataset.theme = theme;
    try {
      localStorage.setItem('dubaiestate-theme-v2', theme);
    } catch {
      // Ignore storage errors
    }
  }, [theme]);

  useEffect(() => {
    let isMounted = true;
    const verifyHealth = async () => {
      try {
        const res = await getHealth();
        if (isMounted && (res.status === 'healthy' || res.status === 'ok')) {
          setBackendHealthy(true);
        }
      } catch {
        if (isMounted) setBackendHealthy(false);
      }
    };

    verifyHealth();
    const interval = setInterval(verifyHealth, 15000);
    return () => {
      isMounted = false;
      clearInterval(interval);
    };
  }, []);

  const handleToggleTheme = () => {
    toggleThemeWithTransition(setTheme);
  };

  const handleExploreTransactions = (areaName = '') => {
    setSelectedAreaFilter(typeof areaName === 'string' ? areaName : '');
    setActiveTab('transactions');
    window.scrollTo({ top: 0, behavior: 'smooth' });
  };

  return (
    <MainLayout
      activeTab={activeTab}
      onTabChange={setActiveTab}
      backendHealthy={backendHealthy}
      theme={theme}
      onToggleTheme={handleToggleTheme}
    >
      <div className="app-container">
        {activeTab === 'dashboard' ? (
          <DashboardView
            theme={theme}
            onNavigateToTransactions={handleExploreTransactions}
          />
        ) : (
          <TransactionsView
            initialArea={selectedAreaFilter}
            onConsumeInitialArea={() => setSelectedAreaFilter('')}
          />
        )}

        <div className="disclaimer-strip-wrap">
          <div className="disclaimer-strip" role="note">
            <InfoIcon size={15} />
            <span>
              <strong>Data Scope Notice:</strong> Metrics reflect verified historical Dubai
              Land Department 2026 sales transactions (Jan 01 – Oct 29, 2026) and are not live
              listings or guaranteed investment returns.
            </span>
          </div>
        </div>
      </div>
    </MainLayout>
  );
}
