/**
 * DubaiEstate AI 360 - Frontend API Client Service
 * 
 * Provides centralized network request handling, query serialization,
 * error handling, and type-safe API communication with the FastAPI backend.
 */

export const API_BASE_URL =
  import.meta.env.VITE_API_BASE_URL || 'http://127.0.0.1:8000';

/**
 * Perform a GET request with error handling and JSON parsing.
 * @param {string} endpoint 
 * @param {Record<string, any>} [params] 
 * @returns {Promise<any>}
 */
async function get(endpoint, params = {}) {
  const url = new URL(`${API_BASE_URL}${endpoint}`);
  
  Object.entries(params).forEach(([key, value]) => {
    if (value !== undefined && value !== null && value !== '') {
      url.searchParams.append(key, String(value));
    }
  });

  const response = await fetch(url.toString(), {
    headers: {
      Accept: 'application/json',
    },
  });

  if (!response.ok) {
    let errorDetail = `Request failed with status: ${response.status}`;
    try {
      const errJson = await response.json();
      if (errJson && errJson.detail) {
        errorDetail = typeof errJson.detail === 'string' 
          ? errJson.detail 
          : JSON.stringify(errJson.detail);
      }
    } catch {
      // Ignore JSON parse error on non-JSON response
    }
    throw new Error(errorDetail);
  }

  return response.json();
}

/**
 * Fetch root backend service metadata.
 */
export async function getRootInfo() {
  return get('/');
}

/**
 * Fetch backend health status.
 */
export async function getHealth() {
  return get('/health');
}

/**
 * Fetch paginated and filtered real estate transactions.
 * @param {Object} query
 * @param {number} [query.page=1]
 * @param {number} [query.pageSize=20]
 * @param {string} [query.area]
 * @param {string} [query.propertyType]
 * @param {string} [query.startDate]
 * @param {string} [query.endDate]
 * @param {number} [query.minValue]
 * @param {number} [query.maxValue]
 */
export async function getTransactions({
  page = 1,
  pageSize = 20,
  area = '',
  propertyType = '',
  startDate = '',
  endDate = '',
  minValue = null,
  maxValue = null,
} = {}) {
  return get('/api/transactions', {
    page,
    page_size: pageSize,
    area,
    property_type: propertyType,
    start_date: startDate,
    end_date: endDate,
    min_value: minValue,
    max_value: maxValue,
  });
}

/**
 * Fetch platform executive summary and KPIs.
 * Supports consistent filtering with GET /api/transactions.
 * @param {Object} [filters]
 * @param {string} [filters.area]
 * @param {string} [filters.propertyType]
 * @param {string} [filters.startDate]
 * @param {string} [filters.endDate]
 */
export async function getSummary({
  area = '',
  propertyType = '',
  startDate = '',
  endDate = '',
} = {}) {
  return get('/api/summary', {
    area,
    property_type: propertyType,
    start_date: startDate,
    end_date: endDate,
  });
}

/**
 * Fetch filter metadata dictionaries (areas, property types).
 */
export async function getMetadata() {
  return get('/api/metadata');
}
