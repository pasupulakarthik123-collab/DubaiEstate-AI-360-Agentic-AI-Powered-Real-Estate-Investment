import React, { useEffect, useState, useMemo } from 'react';
import { getMetadata } from '../../services/api';
import {
  FilterIcon,
  SearchIcon,
  CalendarIcon,
  RefreshIcon,
  CloseIcon,
} from '../common/Icons';
import './Transactions.css';

export default function TransactionFilters({
  filters,
  onFilterChange,
  onApply,
  onReset,
  onClearSingleFilter,
  loading = false,
}) {
  const [metadata, setMetadata] = useState({ areas: [], property_types: [] });
  const [metadataLoading, setMetadataLoading] = useState(true);
  const [areaSearch, setAreaSearch] = useState('');

  useEffect(() => {
    let isMounted = true;
    getMetadata()
      .then((data) => {
        if (isMounted && data) {
          setMetadata({
            areas: data.areas || [],
            property_types: data.property_types || [],
          });
        }
      })
      .catch((err) => {
        console.warn('Failed to load filter metadata:', err);
      })
      .finally(() => {
        if (isMounted) setMetadataLoading(false);
      });
    return () => {
      isMounted = false;
    };
  }, []);

  const filteredAreas = useMemo(() => {
    const q = areaSearch.trim().toLowerCase();
    if (!q) return metadata.areas;
    const matched = metadata.areas.filter((a) => a.toLowerCase().includes(q));
    if (filters.area && !matched.includes(filters.area)) {
      return [filters.area, ...matched];
    }
    return matched;
  }, [areaSearch, metadata.areas, filters.area]);

  const handleDropdownChange = (e) => {
    const { name, value } = e.target;
    onFilterChange(name, value, true);
  };

  const handleDateChange = (e) => {
    const { name, value } = e.target;
    onFilterChange(name, value, false);
  };

  const handleSubmit = (e) => {
    e.preventDefault();
    onApply();
  };

  const activeChips = [];
  if (filters.area) activeChips.push({ key: 'area', label: `Area: ${filters.area}` });
  if (filters.propertyType) {
    activeChips.push({ key: 'propertyType', label: `Type: ${filters.propertyType}` });
  }
  if (filters.startDate) {
    activeChips.push({ key: 'startDate', label: `From: ${filters.startDate}` });
  }
  if (filters.endDate) {
    activeChips.push({ key: 'endDate', label: `To: ${filters.endDate}` });
  }

  return (
    <form className="filters-card" onSubmit={handleSubmit}>
      <div className="filters-header">
        <span className="filters-title">
          <FilterIcon size={16} />
          <span>Market &amp; Community Filters</span>
        </span>
        {activeChips.length > 0 && (
          <span className="filters-active-tag">
            {activeChips.length} Active {activeChips.length === 1 ? 'Filter' : 'Filters'}
          </span>
        )}
      </div>

      <div className="filters-grid">
        {/* Quick Community Search */}
        <div className="filter-group">
          <label htmlFor="filter-area-search">
            <SearchIcon size={13} />
            <span>Quick Search Community</span>
          </label>
          <div className="input-with-icon">
            <SearchIcon size={14} />
            <input
              id="filter-area-search"
              type="text"
              placeholder="Filter community list (e.g. Marina)..."
              value={areaSearch}
              onChange={(e) => setAreaSearch(e.target.value)}
            />
          </div>
        </div>

        {/* Area Filter Dropdown */}
        <div className="filter-group">
          <label htmlFor="filter-area">Community / Area</label>
          <select
            id="filter-area"
            name="area"
            value={filters.area || ''}
            onChange={handleDropdownChange}
            disabled={metadataLoading}
          >
            <option value="">
              {metadataLoading
                ? 'Loading areas...'
                : `All Communities (${filteredAreas.length})`}
            </option>
            {filteredAreas.map((areaName) => (
              <option key={areaName} value={areaName}>
                {areaName}
              </option>
            ))}
          </select>
        </div>

        {/* Property Type Filter Dropdown */}
        <div className="filter-group">
          <label htmlFor="filter-prop-type">Property Type</label>
          <select
            id="filter-prop-type"
            name="propertyType"
            value={filters.propertyType || ''}
            onChange={handleDropdownChange}
            disabled={metadataLoading}
          >
            <option value="">All Classifications</option>
            {metadata.property_types.map((type) => (
              <option key={type} value={type}>
                {type}
              </option>
            ))}
            <option value="Flat">Flat</option>
            <option value="Villa">Villa</option>
            <option value="Office">Office</option>
            <option value="Commercial">Commercial</option>
          </select>
        </div>

        {/* Start Date Filter */}
        <div className="filter-group">
          <label htmlFor="filter-start-date">
            <CalendarIcon size={13} />
            <span>Start Date</span>
          </label>
          <input
            id="filter-start-date"
            type="date"
            name="startDate"
            value={filters.startDate || ''}
            onChange={handleDateChange}
          />
        </div>

        {/* End Date Filter */}
        <div className="filter-group">
          <label htmlFor="filter-end-date">
            <CalendarIcon size={13} />
            <span>End Date</span>
          </label>
          <input
            id="filter-end-date"
            type="date"
            name="endDate"
            value={filters.endDate || ''}
            onChange={handleDateChange}
          />
        </div>
      </div>

      <div className="filters-footer-row">
        {activeChips.length > 0 && (
          <div className="active-chips-row">
            {activeChips.map((chip) => (
              <span key={chip.key} className="filter-chip">
                <span>{chip.label}</span>
                {onClearSingleFilter && (
                  <button
                    type="button"
                    onClick={() => onClearSingleFilter(chip.key)}
                    aria-label={`Remove ${chip.label}`}
                  >
                    <CloseIcon size={12} />
                  </button>
                )}
              </span>
            ))}
          </div>
        )}

        <div className="filters-actions">
          <button
            type="button"
            className="btn-filter-reset"
            onClick={() => {
              setAreaSearch('');
              onReset();
            }}
            disabled={loading}
          >
            <RefreshIcon size={14} />
            <span>Reset Filters</span>
          </button>
          <button type="submit" className="btn-filter-apply" disabled={loading}>
            <FilterIcon size={14} />
            <span>{loading ? 'Applying...' : 'Apply Filters'}</span>
          </button>
        </div>
      </div>
    </form>
  );
}
