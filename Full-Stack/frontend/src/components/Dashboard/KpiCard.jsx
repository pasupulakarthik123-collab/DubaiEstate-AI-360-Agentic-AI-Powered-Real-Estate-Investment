import React from 'react';
import './Dashboard.css';

export default function KpiCard({
  title,
  value,
  unit,
  subtitle,
  badgeText,
  badgeType = 'accent',
  icon = null,
}) {
  return (
    <div className="kpi-card">
      <div className="kpi-header">
        <div className="kpi-title-group">
          {icon && <div className="kpi-icon-box">{icon}</div>}
          <span className="kpi-title">{title}</span>
        </div>
        {badgeText && <span className={`kpi-badge kpi-badge-${badgeType}`}>{badgeText}</span>}
      </div>
      <div className="kpi-body">
        <span className="kpi-value tabular-nums">{value}</span>
        {unit && <span className="kpi-unit">{unit}</span>}
      </div>
      {subtitle && <p className="kpi-subtitle">{subtitle}</p>}
    </div>
  );
}
