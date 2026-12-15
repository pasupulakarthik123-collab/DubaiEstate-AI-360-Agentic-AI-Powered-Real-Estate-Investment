# Day 11 – Market Segments Analysis

## Scope
- Property type comparison
- Off-plan versus Ready comparison
- Area-wise transaction analysis
- Minimum sample threshold: 30 transactions
- Source data is not modified.

## Validation
- **Total unique transactions:** 134,161
- **Property types analysed:** 3
- **Off-plan categories analysed:** 2
- **Areas analysed:** 253
- **Areas with sufficient sample:** 144
- **Low-sample areas:** 109
- **Minimum sample threshold:** 30

## Interpretation Notes
- Transaction count represents distinct transaction IDs.
- Transaction values are summed from recorded TRANS_VALUE.
- Median price per sqm uses the validated PRICE_PER_SQM field.
- Categories with fewer than 30 transactions are flagged as 'Low sample' and should be interpreted cautiously.
- Results describe the supplied transaction dataset, not guaranteed market valuations.
- Dataset coverage is limited to the dates available in the source files.
