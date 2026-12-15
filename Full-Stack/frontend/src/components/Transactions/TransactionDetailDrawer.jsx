import React, { useEffect } from 'react';
import { CloseIcon } from '../common/Icons';
import { formatCurrencyAED, formatDateTime } from './TransactionTable';
import './Transactions.css';

export default function TransactionDetailDrawer({ transaction, onClose }) {
  useEffect(() => {
    if (!transaction) return undefined;
    const handleKeyDown = (e) => {
      if (e.key === 'Escape') onClose();
    };
    window.addEventListener('keydown', handleKeyDown);
    return () => window.removeEventListener('keydown', handleKeyDown);
  }, [transaction, onClose]);

  if (!transaction) return null;

  const areaSqm = transaction.actual_area ?? transaction.procedure_area;
  const pricePerSqm =
    transaction.trans_value && areaSqm && areaSqm > 0
      ? transaction.trans_value / areaSqm
      : null;

  const fields = [
    { label: 'Transaction ID', value: transaction.transaction_number || '-' },
    { label: 'Timestamp', value: formatDateTime(transaction.instance_date) },
    { label: 'Community / Area', value: transaction.area_en || '-' },
    { label: 'Group / Procedure', value: `${transaction.group_en || '-'} • ${transaction.procedure_en || '-'}` },
    { label: 'Classification', value: transaction.prop_type_en || '-' },
    { label: 'Subtype', value: transaction.prop_sb_type_en || '-' },
    { label: 'Development Stage', value: transaction.is_offplan_en || '-' },
    { label: 'Ownership', value: transaction.is_free_hold_en || '-' },
    { label: 'Usage', value: transaction.usage_en || '-' },
    { label: 'Rooms', value: transaction.rooms_en || '-' },
    {
      label: 'Actual Area',
      value:
        transaction.actual_area !== null && transaction.actual_area !== undefined
          ? `${Number(transaction.actual_area).toLocaleString(undefined, { maximumFractionDigits: 2 })} m²`
          : '-',
    },
    {
      label: 'Procedure Area',
      value:
        transaction.procedure_area !== null && transaction.procedure_area !== undefined
          ? `${Number(transaction.procedure_area).toLocaleString(undefined, { maximumFractionDigits: 2 })} m²`
          : '-',
    },
    { label: 'Project', value: transaction.project_en || '-' },
    { label: 'Master Project', value: transaction.master_project_en || '-' },
    {
      label: 'Parking Bays',
      value:
        transaction.parking !== null && transaction.parking !== undefined
          ? String(transaction.parking)
          : '-',
    },
    {
      label: 'Buyers / Sellers',
      value: `${transaction.total_buyer ?? '-'} / ${transaction.total_seller ?? '-'}`,
    },
    { label: 'Nearest Metro', value: transaction.nearest_metro_en || '-' },
    { label: 'Nearest Mall', value: transaction.nearest_mall_en || '-' },
    { label: 'Nearest Landmark', value: transaction.nearest_landmark_en || '-' },
  ];

  return (
    <div
      className="drawer-backdrop"
      onClick={onClose}
      role="dialog"
      aria-modal="true"
      aria-label="Transaction record details"
    >
      <div className="drawer-panel" onClick={(e) => e.stopPropagation()}>
        <div className="drawer-header">
          <div>
            <span className="drawer-eyebrow">Verified DLD Record</span>
            <h3 className="drawer-title">{transaction.area_en || 'Transaction Details'}</h3>
          </div>
          <button
            type="button"
            className="drawer-close-btn"
            onClick={onClose}
            aria-label="Close transaction details"
          >
            <CloseIcon size={16} />
          </button>
        </div>

        <div className="drawer-body">
          <div className="drawer-highlight-box">
            <span className="drawer-highlight-label">Transaction Consideration</span>
            <span className="drawer-highlight-value tabular-nums">
              {formatCurrencyAED(transaction.trans_value)}
            </span>
            <span className="drawer-highlight-sub tabular-nums">
              {pricePerSqm
                ? `Implied Rate: ${formatCurrencyAED(pricePerSqm)} / m² (Actual Area)`
                : 'Rate per m² unavailable'}
            </span>
          </div>

          <div>
            <div className="drawer-section-title">All Registry Attributes</div>
            <div className="drawer-grid">
              {fields.map((field) => (
                <div key={field.label} className="drawer-field">
                  <span className="drawer-field-label">{field.label}</span>
                  <span className="drawer-field-val tabular-nums">{field.value}</span>
                </div>
              ))}
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}
