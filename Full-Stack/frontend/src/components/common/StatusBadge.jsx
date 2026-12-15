import React from 'react';
import './Common.css';

export default function StatusBadge({ label, type = 'info', pulse = false }) {
  return (
    <span
      className={`status-badge status-badge-${type} ${pulse ? 'status-badge-pulse' : ''}`}
    >
      <span className="status-dot" />
      {label}
    </span>
  );
}
