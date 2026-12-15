import React, { useEffect, useState, useCallback, useRef } from 'react';
import { getTransactions, getSummary } from '../../services/api';
import TransactionFilters from './TransactionFilters';
import TransactionTable, { formatCurrencyAED } from './TransactionTable';
import PaginationControls from './PaginationControls';
import TransactionDetailDrawer from './TransactionDetailDrawer';
import { useParallax } from '../../hooks/useMotion';
import {
  AlertTriangleIcon,
  FolderEmptyIcon,
  RefreshIcon,
  LayersIcon,
} from '../common/Icons';
import './Transactions.css';

const DEFAULT_FILTERS = {
  area: '',
  propertyType: '',
  startDate: '',
  endDate: '',
};

/**
 * Format large AED amounts into readable shorthand (e.g. ~ AED 410.12B).
 */
function formatShorthandAED(amount) {
  if (amount === null || amount === undefined || isNaN(amount)) return 'AED 0.00';
  const num = Number(amount);
  const abs = Math.abs(num);
  if (abs >= 1e9) {
    return `~ AED ${(num / 1e9).toFixed(2)}B`;
  }
  if (abs >= 1e6) {
    return `~ AED ${(num / 1e6).toFixed(2)}M`;
  }
  return formatCurrencyAED(num);
}

export default function TransactionsView({ initialArea = '', onConsumeInitialArea }) {
  const [filters, setFilters] = useState(() => ({
    ...DEFAULT_FILTERS,
    area: initialArea || '',
  }));
  const [page, setPage] = useState(1);
  const [pageSize, setPageSize] = useState(20);
  const [selectedTx, setSelectedTx] = useState(null);

  const [data, setData] = useState({
    items: [],
    total: 0,
    totalPages: 0,
  });

  const [summary, setSummary] = useState(null);
  const [loading, setLoading] = useState(true);
  const [summaryLoading, setSummaryLoading] = useState(true);
  const [error, setError] = useState(null);

  const requestIdRef = useRef(0);
  const kpiParallax = useParallax(0.035, 14);

  const fetchAllData = useCallback(
    async (appliedFilters, targetPage, targetPageSize) => {
      const currentRequestId = ++requestIdRef.current;
      setLoading(true);
      setSummaryLoading(true);
      setError(null);

      try {
        const [txRes, sumRes] = await Promise.all([
          getTransactions({
            page: targetPage,
            pageSize: targetPageSize,
            area: appliedFilters.area,
            propertyType: appliedFilters.propertyType,
            startDate: appliedFilters.startDate,
            endDate: appliedFilters.endDate,
          }),
          getSummary({
            area: appliedFilters.area,
            propertyType: appliedFilters.propertyType,
            startDate: appliedFilters.startDate,
            endDate: appliedFilters.endDate,
          }),
        ]);

        if (currentRequestId !== requestIdRef.current) {
          return;
        }

        setData({
          items: txRes.items || [],
          total: txRes.total || 0,
          totalPages: txRes.total_pages || 0,
        });
        setSummary(sumRes);
      } catch (err) {
        if (currentRequestId === requestIdRef.current) {
          setError(err.message || 'Error communicating with backend API.');
        }
      } finally {
        if (currentRequestId === requestIdRef.current) {
          setLoading(false);
          setSummaryLoading(false);
        }
      }
    },
    []
  );

  const fetchPageOnly = useCallback(
    async (appliedFilters, targetPage, targetPageSize) => {
      const currentRequestId = ++requestIdRef.current;
      setLoading(true);
      setError(null);

      try {
        const txRes = await getTransactions({
          page: targetPage,
          pageSize: targetPageSize,
          area: appliedFilters.area,
          propertyType: appliedFilters.propertyType,
          startDate: appliedFilters.startDate,
          endDate: appliedFilters.endDate,
        });

        if (currentRequestId !== requestIdRef.current) {
          return;
        }

        setData({
          items: txRes.items || [],
          total: txRes.total || 0,
          totalPages: txRes.total_pages || 0,
        });
      } catch (err) {
        if (currentRequestId === requestIdRef.current) {
          setError(err.message || 'Error communicating with backend API.');
        }
      } finally {
        if (currentRequestId === requestIdRef.current) {
          setLoading(false);
        }
      }
    },
    []
  );

  useEffect(() => {
    const startFilters = { ...DEFAULT_FILTERS, area: initialArea || '' };
    setFilters(startFilters);
    setPage(1);
    fetchAllData(startFilters, 1, 20);
    if (initialArea && onConsumeInitialArea) {
      onConsumeInitialArea();
    }
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, []);

  const handleFilterChange = (field, value, autoApply = false) => {
    const nextFilters = { ...filters, [field]: value };
    setFilters(nextFilters);

    if (autoApply) {
      setPage(1);
      fetchAllData(nextFilters, 1, pageSize);
    }
  };

  const handleClearSingleFilter = (field) => {
    const nextFilters = { ...filters, [field]: '' };
    setFilters(nextFilters);
    setPage(1);
    fetchAllData(nextFilters, 1, pageSize);
  };

  const handleApplyFilters = () => {
    setPage(1);
    fetchAllData(filters, 1, pageSize);
  };

  const handleResetFilters = () => {
    setFilters(DEFAULT_FILTERS);
    setPage(1);
    fetchAllData(DEFAULT_FILTERS, 1, pageSize);
  };

  const handlePageChange = (newPage) => {
    setPage(newPage);
    fetchPageOnly(filters, newPage, pageSize);
  };

  const handlePageSizeChange = (newSize) => {
    setPageSize(newSize);
    setPage(1);
    fetchPageOnly(filters, 1, newSize);
  };

  const kpiCount =
    summary?.kpis?.transaction_count ?? summary?.total_transactions ?? 0;
  const kpiTotalValue =
    summary?.kpis?.total_transaction_value ?? summary?.total_value_aed ?? 0;
  const kpiMedianValue =
    summary?.kpis?.median_transaction_value ?? summary?.median_value_aed ?? 0;
  const kpiAreas =
    summary?.kpis?.distinct_areas ?? summary?.distinct_areas ?? 0;

  return (
    <div className="transactions-view">
      <div className="view-header">
        <div>
          <span className="section-eyebrow">
            <span className="section-eyebrow-dot" />
            <span>Registry Explorer • Synchronized KPIs</span>
          </span>
          <h2>
            Transaction <span className="view-header-serif">Explorer.</span>
          </h2>
          <p className="view-subtitle">
            Search, filter, and inspect verified individual transaction records with
            synchronized KPI tracking.
          </p>
        </div>
        <span className="view-header-pill">
          <LayersIcon size={14} />
          <span>Click any row for 22-field registry details</span>
        </span>
      </div>

      {/* Synchronized Summary KPI Cards */}
      <div ref={kpiParallax.ref} className="summary-kpis-container">
        <div
          className={`summary-kpis-grid parallax-layer ${
            summaryLoading ? 'kpis-updating' : ''
          }`}
          style={kpiParallax.style}
        >
          <div className="kpi-summary-card">
            <div className="kpi-card-header">
              <span className="kpi-label">Transaction Count</span>
              <span className="kpi-badge badge-volume">Volume</span>
            </div>
            <div className="kpi-value-main tabular-nums">
              {summaryLoading ? '...' : kpiCount.toLocaleString()}
            </div>
            <div className="kpi-meta">Total matching records</div>
          </div>

          <div className="kpi-summary-card">
            <div className="kpi-card-header">
              <span className="kpi-label">Total Transaction Value</span>
              <span className="kpi-badge badge-currency">AED</span>
            </div>
            <div className="kpi-value-main tabular-nums">
              {summaryLoading ? '...' : formatCurrencyAED(kpiTotalValue)}
            </div>
            <div className="kpi-meta tabular-nums">
              {summaryLoading ? '...' : formatShorthandAED(kpiTotalValue)}
            </div>
          </div>

          <div className="kpi-summary-card">
            <div className="kpi-card-header">
              <span className="kpi-label">Median Transaction Value</span>
              <span className="kpi-badge badge-median">Midpoint</span>
            </div>
            <div className="kpi-value-main tabular-nums">
              {summaryLoading ? '...' : formatCurrencyAED(kpiMedianValue)}
            </div>
            <div className="kpi-meta">Robust median benchmark</div>
          </div>

          <div className="kpi-summary-card">
            <div className="kpi-card-header">
              <span className="kpi-label">Distinct Areas</span>
              <span className="kpi-badge badge-geo">Geography</span>
            </div>
            <div className="kpi-value-main tabular-nums">
              {summaryLoading ? '...' : kpiAreas.toLocaleString()}
            </div>
            <div className="kpi-meta">Active Dubai communities</div>
          </div>
        </div>
      </div>

      {/* Filter Component */}
      <TransactionFilters
        filters={filters}
        onFilterChange={handleFilterChange}
        onApply={handleApplyFilters}
        onReset={handleResetFilters}
        onClearSingleFilter={handleClearSingleFilter}
        loading={loading || summaryLoading}
      />

      {/* Main Table Card */}
      <div className="table-card">
        {loading && (
          <div className="table-skeleton" aria-busy="true" aria-label="Loading transactions">
            {[1, 2, 3, 4, 5, 6].map((row) => (
              <div key={row} className="table-skeleton-row">
                <div className="skeleton-block" style={{ height: '18px' }} />
                <div className="skeleton-block" style={{ height: '18px' }} />
                <div className="skeleton-block" style={{ height: '18px' }} />
                <div className="skeleton-block" style={{ height: '18px' }} />
                <div className="skeleton-block" style={{ height: '18px' }} />
                <div className="skeleton-block" style={{ height: '18px' }} />
              </div>
            ))}
          </div>
        )}

        {!loading && error && (
          <div className="state-container state-error">
            <div className="state-icon-box state-icon-error">
              <AlertTriangleIcon size={26} />
            </div>
            <h3>Unable to fetch transactions</h3>
            <p className="error-text">{error}</p>
            <button
              type="button"
              className="btn-retry"
              onClick={() => fetchAllData(filters, page, pageSize)}
            >
              <RefreshIcon size={14} />
              <span>Retry Query</span>
            </button>
          </div>
        )}

        {!loading && !error && data.items.length === 0 && (
          <div className="state-container state-empty">
            <div className="state-icon-box state-icon-empty">
              <FolderEmptyIcon size={26} />
            </div>
            <h3>No transactions found</h3>
            <p className="empty-text">
              No records match your selected filter criteria. Try broadening your dates or
              selecting a different community.
            </p>
            <button
              type="button"
              className="btn-filter-reset"
              onClick={handleResetFilters}
            >
              <RefreshIcon size={14} />
              <span>Clear All Filters</span>
            </button>
          </div>
        )}

        {!loading && !error && data.items.length > 0 && (
          <>
            <div className="table-toolbar">
              <span>
                Page <strong className="tabular-nums">{page}</strong> of{' '}
                <strong className="tabular-nums">{data.totalPages.toLocaleString()}</strong>
              </span>
              <span className="tabular-nums">
                <strong>{data.total.toLocaleString()}</strong> matching records
              </span>
            </div>
            <TransactionTable
              items={data.items}
              onSelectTransaction={(tx) => setSelectedTx(tx)}
            />
            <PaginationControls
              page={page}
              pageSize={pageSize}
              total={data.total}
              totalPages={data.totalPages}
              onPageChange={handlePageChange}
              onPageSizeChange={handlePageSizeChange}
              disabled={loading}
            />
          </>
        )}
      </div>

      <TransactionDetailDrawer
        transaction={selectedTx}
        onClose={() => setSelectedTx(null)}
      />
    </div>
  );
}
