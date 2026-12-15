import React from 'react';
import {
  ChevronsLeftIcon,
  ChevronLeftIcon,
  ChevronRightIcon,
  ChevronsRightIcon,
} from '../common/Icons';
import './Transactions.css';

function buildPageNumbers(current, totalPages) {
  if (totalPages <= 1) return [];
  if (totalPages <= 7) {
    return Array.from({ length: totalPages }, (_, i) => i + 1);
  }
  const pages = [1];
  if (current > 3) pages.push('ellipsis-start');
  const start = Math.max(2, current - 1);
  const end = Math.min(totalPages - 1, current + 1);
  for (let p = start; p <= end; p += 1) {
    pages.push(p);
  }
  if (current < totalPages - 2) pages.push('ellipsis-end');
  pages.push(totalPages);
  return pages;
}

export default function PaginationControls({
  page,
  pageSize,
  total,
  totalPages,
  onPageChange,
  onPageSizeChange,
  disabled = false,
}) {
  const startRecord = total === 0 ? 0 : (page - 1) * pageSize + 1;
  const endRecord = Math.min(page * pageSize, total);
  const safeTotalPages = Math.max(totalPages, 1);
  const isFirstPage = page <= 1 || total === 0;
  const isLastPage = page >= totalPages || total === 0;
  const pageNumbers = buildPageNumbers(page, totalPages);

  return (
    <div className="pagination-bar">
      <div className="pagination-info tabular-nums">
        Showing <strong>{startRecord.toLocaleString()}</strong> to{' '}
        <strong>{endRecord.toLocaleString()}</strong> of{' '}
        <strong>{total.toLocaleString()}</strong> transactions
      </div>

      <div className="pagination-controls">
        <div className="page-size-selector">
          <label htmlFor="page-size-select">Per page:</label>
          <select
            id="page-size-select"
            value={pageSize}
            onChange={(e) => onPageSizeChange(Number(e.target.value))}
            disabled={disabled}
          >
            <option value={10}>10</option>
            <option value={20}>20</option>
            <option value={50}>50</option>
            <option value={100}>100</option>
          </select>
        </div>

        <div className="page-buttons">
          <button
            type="button"
            className="btn-page"
            disabled={disabled || isFirstPage}
            onClick={() => onPageChange(1)}
            title="First Page"
            aria-label="First Page"
          >
            <ChevronsLeftIcon size={14} />
            <span>First</span>
          </button>
          <button
            type="button"
            className="btn-page"
            disabled={disabled || isFirstPage}
            onClick={() => onPageChange(page - 1)}
            title="Previous Page"
            aria-label="Previous Page"
          >
            <ChevronLeftIcon size={14} />
            <span>Prev</span>
          </button>

          {pageNumbers.map((item) =>
            typeof item === 'string' ? (
              <span key={item} className="page-ellipsis">
                &hellip;
              </span>
            ) : (
              <button
                key={item}
                type="button"
                className={`btn-page tabular-nums ${
                  item === page ? 'btn-page-active' : ''
                }`}
                disabled={disabled}
                onClick={() => onPageChange(item)}
                aria-current={item === page ? 'page' : undefined}
              >
                {item.toLocaleString()}
              </button>
            )
          )}

          {pageNumbers.length === 0 && (
            <span className="page-indicator tabular-nums">
              Page <strong>{total === 0 ? 0 : page}</strong> of{' '}
              <strong>{safeTotalPages}</strong>
            </span>
          )}

          <button
            type="button"
            className="btn-page"
            disabled={disabled || isLastPage}
            onClick={() => onPageChange(page + 1)}
            title="Next Page"
            aria-label="Next Page"
          >
            <span>Next</span>
            <ChevronRightIcon size={14} />
          </button>
          <button
            type="button"
            className="btn-page"
            disabled={disabled || isLastPage}
            onClick={() => onPageChange(totalPages)}
            title="Last Page"
            aria-label="Last Page"
          >
            <span>Last</span>
            <ChevronsRightIcon size={14} />
          </button>
        </div>
      </div>
    </div>
  );
}
