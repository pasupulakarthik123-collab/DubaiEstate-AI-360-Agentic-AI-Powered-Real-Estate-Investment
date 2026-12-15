# DubaiEstate AI 360 — Known Limitations & Scope Boundaries

## 1. Domain & Scope Boundaries

1. **Transaction-Only Dataset:**
   - The provided datasets (`dubai_transactions_2026_part_1.csv` and `dubai_transactions_2026_part_2.csv`) contain recorded sale, transfer, and mortgage transaction procedures.
   - **No Rental or Tenancy Data:** In accordance with non-negotiable guidelines, no rental yield, capitalization rate (cap rate), occupancy rate, maintenance cost, or tenancy contract calculations are manufactured or fabricated from this sales transaction data.
2. **Read-Only Dataset Integrity:**
   - The original CSV files in `DataSets/` are treated as strictly immutable. No synthetic rows have been appended to or removed from the source files.
3. **Temporal Bounds:**
   - The ingested transaction records span the 2026 calendar year. Historical records prior to 2026 or future projections beyond the dataset are out of scope for Week 1.

---

## 2. Technical Limitations

1. **In-Memory Caching:**
   - In Week 1, datasets are loaded into an in-memory pandas DataFrame on service startup (~0.62 seconds warm-up time, ~120 MB RAM footprint).
   - This provides sub-millisecond query responses for 134,185 records. However, for multi-million row datasets in future production stages, a persistent relational or columnar database (e.g. PostgreSQL + DuckDB) should be introduced.
2. **Single-Node Execution:**
   - The FastAPI backend currently runs as a single Uvicorn ASGI instance. Multi-worker synchronization or Redis-backed caching is scheduled for later production scaling milestones.
3. **Fuzzy Search:**
   - Community and area filtering currently uses case-insensitive substring matching (`str.contains`). Levenshtein/Trigram fuzzy matching is not yet implemented in Week 1.
