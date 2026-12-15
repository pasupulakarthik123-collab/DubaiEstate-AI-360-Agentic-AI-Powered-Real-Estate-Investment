import React from 'react';
import Header from './Header';
import Footer from './Footer';
import './Layout.css';

export default function MainLayout({
  children,
  activeTab,
  onTabChange,
  backendHealthy,
  theme,
  onToggleTheme,
}) {
  return (
    <div className="app-layout">
      <Header
        activeTab={activeTab}
        onTabChange={onTabChange}
        backendHealthy={backendHealthy}
        theme={theme}
        onToggleTheme={onToggleTheme}
      />
      <main className="main-content">{children}</main>
      <Footer
        onNavigateTab={onTabChange}
        theme={theme}
        onToggleTheme={onToggleTheme}
      />
    </div>
  );
}
