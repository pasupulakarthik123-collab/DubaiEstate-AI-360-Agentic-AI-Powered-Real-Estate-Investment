import React from 'react';
import './Transactions.css';

/**
 * Format currency in UAE Dirhams (AED) with two decimal places.
 */
export function formatCurrencyAED(value) {
  if (value === null || value === undefined || value === '') return '-';
  const num = Number(value);
  if (isNaN(num)) return '-';
  return `AED ${num.toLocaleString(undefined, {
    minimumFractionDigits: 2,
    maximumFractionDigits: 2,
  })}`;
}

/**
 * Format date consistently (YYYY-MM-DD HH:MM:SS).
 */
export function formatDateTime(dateStr) {
  if (!dateStr || typeof dateStr !== 'string') return '-';
  const trimmed = dateStr.trim();
  return trimmed || '-';
}

export default function TransactionTable({ items = [], onSelectTransaction }) {
  return (
    <div className="table-responsive-container">
      <table className="transactions-table">
        <thead>
          <tr>
            <th>Transaction ID</th>
            <th>Date &amp; Time</th>
            <th>Community / Area</th>
            <th>Classification</th>
            <th>Subtype</th>
            <th>Transaction Value</th>
            <th>Property Size</th>
            <th>Procedure</th>
            <th aria-label="Inspect" />
          </tr>
        </thead>
        <tbody>
          {items.map((tx, idx) => {
            const propTypeLower = (tx.prop_type_en || '').toLowerCase();
            const badgeClass =
              propTypeLower === 'unit'
                ? 'pill-unit'
                : propTypeLower === 'building'
                ? 'pill-building'
                : propTypeLower === 'land'
                ? 'pill-land'
                : 'pill-default';

            const sizeVal = tx.actual_area ?? tx.procedure_area;

            return (
              <tr
                key={`${tx.transaction_number || 'tx'}-${idx}`}
                className={onSelectTransaction ? 'tx-row-clickable' : ''}
                onClick={() => onSelectTransaction && onSelectTransaction(tx)}
              >
                <td className="tx-id">
                  <code>{tx.transaction_number || '-'}</code>
                </td>
                <td className="tx-date tabular-nums">{formatDateTime(tx.instance_date)}</td>
                <td className="tx-area">
                  <div className="tx-area-cell">
                    <span className="tx-area-name">{tx.area_en || '-'}</span>
                    {tx.project_en && (
                      <span className="tx-project-sub" title={tx.project_en}>
                        {tx.project_en}
                      </span>
                    )}
                  </div>
                </td>
                <td>
                  <span className={`pill-type ${badgeClass}`}>
                    {tx.prop_type_en || '-'}
                  </span>
                  {tx.is_offplan_en && (
                    <span className="pill-stage">{tx.is_offplan_en}</span>
                  )}
                </td>
                <td className="tx-subtype">{tx.prop_sb_type_en || '-'}</td>
                <td className="tx-value tabular-nums">
                  {formatCurrencyAED(tx.trans_value)}
                </td>
                <td className="tx-area-sqm tabular-nums">
                  {sizeVal !== null && sizeVal !== undefined
                    ? `${Number(sizeVal).toLocaleString(undefined, {
                        maximumFractionDigits: 2,
                      })} m²`
                    : '-'}
                </td>
                <td className="tx-procedure">{tx.procedure_en || '-'}</td>
                <td>
                  {onSelectTransaction && (
                    <span className="tx-inspect-hint">Inspect &rarr;</span>
                  )}
                </td>
              </tr>
            );
          })}
        </tbody>
      </table>
    </div>
  );
}
