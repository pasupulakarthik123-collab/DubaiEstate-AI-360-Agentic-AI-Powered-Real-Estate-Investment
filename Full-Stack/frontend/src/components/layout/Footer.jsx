import React, { useEffect, useState } from 'react';
import RollingText from '../common/RollingText';
import { SunIcon, MoonIcon } from '../common/Icons';
import { API_BASE_URL } from '../../services/api';

function formatDubaiTime() {
  try {
    return new Intl.DateTimeFormat('en-US', {
      hour: 'numeric',
      minute: '2-digit',
      hour12: true,
      timeZone: 'Asia/Dubai',
    }).format(new Date());
  } catch {
    return new Date().toLocaleTimeString([], { hour: 'numeric', minute: '2-digit' });
  }
}

export default function Footer({ onNavigateTab, theme = 'dark', onToggleTheme }) {
  const [timeText, setTimeText] = useState(formatDubaiTime);
  const currentYear = new Date().getFullYear();

  useEffect(() => {
    const timer = setInterval(() => {
      setTimeText(formatDubaiTime());
    }, 30000);
    return () => clearInterval(timer);
  }, []);

  const jumpToSection = (sectionId) => {
    if (onNavigateTab) {
      onNavigateTab('dashboard');
    }
    setTimeout(() => {
      const el = document.getElementById(sectionId);
      if (el) {
        el.scrollIntoView({ behavior: 'smooth', block: 'start' });
      } else {
        window.scrollTo({ top: 0, behavior: 'smooth' });
      }
    }, 60);
  };

  return (
    <footer id="contact" className="portfolio-footer">
      {/* Top 3-Column Editorial Grid */}
      <div className="footer-top-grid-wrap">
        <div className="footer-top-grid">
          {/* Column 1: Menu */}
          <div className="footer-col">
            <span className="footer-pill-label">Menu</span>
            <ul className="footer-menu-grid">
              <li>
                <button
                  type="button"
                  className="rolling-link footer-nav-link"
                  onClick={() => jumpToSection('home')}
                >
                  <RollingText text="Home" />
                </button>
              </li>
              <li>
                <button
                  type="button"
                  className="rolling-link footer-nav-link"
                  onClick={() => jumpToSection('kpi-telemetry')}
                >
                  <RollingText text="Telemetry" />
                </button>
              </li>
              <li>
                <button
                  type="button"
                  className="rolling-link footer-nav-link"
                  onClick={() => jumpToSection('echarts-analytics')}
                >
                  <RollingText text="Analytics" />
                </button>
              </li>
              <li>
                <button
                  type="button"
                  className="rolling-link footer-nav-link"
                  onClick={() => jumpToSection('top-communities')}
                >
                  <RollingText text="Communities" />
                </button>
              </li>
              <li>
                <button
                  type="button"
                  className="rolling-link footer-nav-link"
                  onClick={() => {
                    onNavigateTab && onNavigateTab('transactions');
                    window.scrollTo({ top: 0, behavior: 'smooth' });
                  }}
                >
                  <RollingText text="Explorer" />
                </button>
              </li>
            </ul>
          </div>

          {/* Column 2: Platform & API */}
          <div className="footer-col">
            <span className="footer-pill-label">Platform &amp; API</span>
            <ul className="footer-links-list">
              <li>
                <a
                  href="https://github.com/NEOSKILLZ/DubaiEstate-AI-360-Agentic-AI-Powered-Real-Estate-Investment"
                  target="_blank"
                  rel="noreferrer"
                  className="rolling-link footer-nav-link"
                >
                  <RollingText text="GitHub Repo" />
                </a>
              </li>
              <li>
                <a
                  href={`${API_BASE_URL}/docs`}
                  target="_blank"
                  rel="noreferrer"
                  className="rolling-link footer-nav-link"
                >
                  <RollingText text="Swagger API" />
                </a>
              </li>
              <li>
                <a
                  href={`${API_BASE_URL}/redoc`}
                  target="_blank"
                  rel="noreferrer"
                  className="rolling-link footer-nav-link"
                >
                  <RollingText text="ReDoc Spec" />
                </a>
              </li>
              <li>
                <a
                  href={`${API_BASE_URL}/health`}
                  target="_blank"
                  rel="noreferrer"
                  className="rolling-link footer-nav-link"
                >
                  <RollingText text="Health Check" />
                </a>
              </li>
            </ul>
          </div>

          {/* Column 3: Dataset & Scope */}
          <div className="footer-col footer-col-right">
            <span className="footer-pill-label">Dataset &amp; Scope</span>
            <div className="footer-contact-stack">
              <span className="footer-contact-email">134,185 Verified DLD Sales</span>
              <span className="footer-contact-phone tabular-nums">
                Jan 01 – Oct 29, 2026
              </span>
              <p className="footer-contact-location">
                Dubai, UAE &bull; AED &amp; m² Standardized
              </p>
            </div>
          </div>
        </div>
      </div>

      {/* Middle Full-Bleed Oversized Marquee Band */}
      <div className="footer-marquee-band marquee-mask" aria-hidden="true">
        <div className="marquee-track-left">
          {[0, 1, 2, 3].map((idx) => (
            <div key={idx} className="footer-marquee-item">
              <span className="footer-marquee-display">DUBAIESTATE</span>
              <span className="footer-marquee-serif">AI 360</span>
              <span className="footer-marquee-dot" />
              <span className="footer-marquee-display">REAL ESTATE</span>
              <span className="footer-marquee-serif">INTELLIGENCE</span>
              <span className="footer-marquee-dot" />
            </div>
          ))}
        </div>
      </div>

      {/* Bottom Utility Bar */}
      <div className="footer-bottom-bar">
        <div className="footer-bottom-left">
          <span>&copy; {currentYear} DubaiEstate AI 360</span>
          <span className="footer-disclaimer-mini">
            &bull; Historical DLD 2026 transactions only (non-advisory)
          </span>
        </div>

        <div className="footer-bottom-right">
          <span className="footer-live-badge">
            <span className="footer-live-dot" />
            <span>WEEK 3 DAY 15 &bull; DLD 2026 DATASET</span>
          </span>

          <span className="footer-clock tabular-nums">
            {timeText} IN DUBAI, UAE
          </span>

          {onToggleTheme && (
            <button
              type="button"
              className="footer-theme-btn"
              onClick={onToggleTheme}
            >
              {theme === 'dark' ? <SunIcon size={13} /> : <MoonIcon size={13} />}
              <span>{theme === 'dark' ? 'Light Mode' : 'Dark Mode'}</span>
            </button>
          )}
        </div>
      </div>
    </footer>
  );
}
