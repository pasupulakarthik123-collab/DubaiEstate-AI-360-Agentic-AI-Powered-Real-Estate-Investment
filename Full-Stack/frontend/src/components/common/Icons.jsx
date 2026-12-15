import React from 'react';

const defaultProps = {
  width: 18,
  height: 18,
  viewBox: '0 0 24 24',
  fill: 'none',
  stroke: 'currentColor',
  strokeWidth: 1.85,
  strokeLinecap: 'round',
  strokeLinejoin: 'round',
  'aria-hidden': true,
};

export function SkylineLogoIcon({ size = 20 }) {
  return (
    <svg {...defaultProps} width={size} height={size}>
      <path d="M3 21h18" />
      <path d="M5 21V9l4-2v14" />
      <path d="M9 21V4l5-2v19" />
      <path d="M14 21v-9l5 2v7" />
      <path d="M11.5 2v-1" />
    </svg>
  );
}

export function DashboardIcon({ size = 16 }) {
  return (
    <svg {...defaultProps} width={size} height={size}>
      <rect x="3" y="3" width="7" height="9" rx="1.5" />
      <rect x="14" y="3" width="7" height="5" rx="1.5" />
      <rect x="14" y="12" width="7" height="9" rx="1.5" />
      <rect x="3" y="16" width="7" height="5" rx="1.5" />
    </svg>
  );
}

export function TableIcon({ size = 16 }) {
  return (
    <svg {...defaultProps} width={size} height={size}>
      <rect x="3" y="4" width="18" height="16" rx="2" />
      <path d="M3 10h18" />
      <path d="M9 10v10" />
    </svg>
  );
}

export function SearchIcon({ size = 16 }) {
  return (
    <svg {...defaultProps} width={size} height={size}>
      <circle cx="11" cy="11" r="7" />
      <path d="m20 20-3.5-3.5" />
    </svg>
  );
}

export function FilterIcon({ size = 16 }) {
  return (
    <svg {...defaultProps} width={size} height={size}>
      <path d="M4 6h16" />
      <path d="M7 12h10" />
      <path d="M10 18h4" />
    </svg>
  );
}

export function CalendarIcon({ size = 15 }) {
  return (
    <svg {...defaultProps} width={size} height={size}>
      <rect x="3" y="4" width="18" height="18" rx="2" />
      <path d="M16 2v4" />
      <path d="M8 2v4" />
      <path d="M3 10h18" />
    </svg>
  );
}

export function RefreshIcon({ size = 15 }) {
  return (
    <svg {...defaultProps} width={size} height={size}>
      <path d="M3 12a9 9 0 0 1 15-6.7L21 8" />
      <path d="M21 3v5h-5" />
      <path d="M21 12a9 9 0 0 1-15 6.7L3 16" />
      <path d="M3 21v-5h5" />
    </svg>
  );
}

export function ArrowRightIcon({ size = 16 }) {
  return (
    <svg {...defaultProps} width={size} height={size}>
      <path d="M5 12h14" />
      <path d="m13 6 6 6-6 6" />
    </svg>
  );
}

export function TrendUpIcon({ size = 18 }) {
  return (
    <svg {...defaultProps} width={size} height={size}>
      <path d="m3 17 6-6 4 4 8-8" />
      <path d="M15 7h6v6" />
    </svg>
  );
}

export function CurrencyIcon({ size = 18 }) {
  return (
    <svg {...defaultProps} width={size} height={size}>
      <circle cx="12" cy="12" r="9" />
      <path d="M14.5 9a3 3 0 0 0-5 2v2a3 3 0 0 0 5 2" />
      <path d="M8 11h5" />
      <path d="M8 13h5" />
    </svg>
  );
}

export function MapPinIcon({ size = 18 }) {
  return (
    <svg {...defaultProps} width={size} height={size}>
      <path d="M12 21s7-5.5 7-11a7 7 0 1 0-14 0c0 5.5 7 11 7 11z" />
      <circle cx="12" cy="10" r="2.5" />
    </svg>
  );
}

export function LayersIcon({ size = 18 }) {
  return (
    <svg {...defaultProps} width={size} height={size}>
      <path d="m12 3 9 4.5-9 4.5-9-4.5Z" />
      <path d="m3 12 9 4.5 9-4.5" />
      <path d="m3 16.5 9 4.5 9-4.5" />
    </svg>
  );
}

export function SparklesIcon({ size = 16 }) {
  return (
    <svg {...defaultProps} width={size} height={size}>
      <path d="M12 3l1.6 4.4L18 9l-4.4 1.6L12 15l-1.6-4.4L6 9l4.4-1.6Z" />
      <path d="M5 17l.7 1.8L7.5 19.5l-1.8.7L5 22l-.7-1.8-1.8-.7 1.8-.7Z" />
      <path d="M19 14l.6 1.4 1.4.6-1.4.6-.6 1.4-.6-1.4-1.4-.6 1.4-.6Z" />
    </svg>
  );
}

export function AlertTriangleIcon({ size = 28 }) {
  return (
    <svg {...defaultProps} width={size} height={size}>
      <path d="M10.3 3.9 1.8 18a2 2 0 0 0 1.7 3h17a2 2 0 0 0 1.7-3L13.7 3.9a2 2 0 0 0-3.4 0Z" />
      <path d="M12 9v4" />
      <path d="M12 17h.01" />
    </svg>
  );
}

export function FolderEmptyIcon({ size = 28 }) {
  return (
    <svg {...defaultProps} width={size} height={size}>
      <path d="M3 7a2 2 0 0 1 2-2h4l2 2h8a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2Z" />
      <path d="M9 13h6" />
    </svg>
  );
}

export function InfoIcon({ size = 15 }) {
  return (
    <svg {...defaultProps} width={size} height={size}>
      <circle cx="12" cy="12" r="9" />
      <path d="M12 16v-4" />
      <path d="M12 8h.01" />
    </svg>
  );
}

export function SunIcon({ size = 16 }) {
  return (
    <svg {...defaultProps} width={size} height={size}>
      <circle cx="12" cy="12" r="4" />
      <path d="M12 2v2" />
      <path d="M12 20v2" />
      <path d="m4.9 4.9 1.4 1.4" />
      <path d="m17.7 17.7 1.4 1.4" />
      <path d="M2 12h2" />
      <path d="M20 12h2" />
      <path d="m6.3 17.7-1.4 1.4" />
      <path d="m19.1 4.9-1.4 1.4" />
    </svg>
  );
}

export function MoonIcon({ size = 16 }) {
  return (
    <svg {...defaultProps} width={size} height={size}>
      <path d="M12 3a6 6 0 0 0 9 9 9 9 0 1 1-9-9Z" />
    </svg>
  );
}

export function CloseIcon({ size = 16 }) {
  return (
    <svg {...defaultProps} width={size} height={size}>
      <path d="M18 6 6 18" />
      <path d="m6 6 12 12" />
    </svg>
  );
}

export function ChevronLeftIcon({ size = 15 }) {
  return (
    <svg {...defaultProps} width={size} height={size}>
      <path d="m15 18-6-6 6-6" />
    </svg>
  );
}

export function ChevronRightIcon({ size = 15 }) {
  return (
    <svg {...defaultProps} width={size} height={size}>
      <path d="m9 18 6-6-6-6" />
    </svg>
  );
}

export function ChevronsLeftIcon({ size = 15 }) {
  return (
    <svg {...defaultProps} width={size} height={size}>
      <path d="m11 17-5-5 5-5" />
      <path d="m18 17-5-5 5-5" />
    </svg>
  );
}

export function ChevronsRightIcon({ size = 15 }) {
  return (
    <svg {...defaultProps} width={size} height={size}>
      <path d="m6 17 5-5-5-5" />
      <path d="m13 17 5-5-5-5" />
    </svg>
  );
}
