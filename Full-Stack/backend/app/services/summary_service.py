"""DubaiEstate AI 360 - Summary Service (Week 2 Day 3).

Encapsulates aggregate KPI calculations and distribution metrics for executive
dashboards and filtered market intelligence queries.
"""

from __future__ import annotations

import math
from typing import Optional, Dict, Any, List
import pandas as pd

from app.utils.data_loader import data_loader
from app.services.transaction_service import transaction_service
from app.schemas.summary import (
    SummaryResponse,
    SummaryKPIs,
    MonthlyActivityItem,
    PropertyTypeBreakdownItem,
    TopAreaItem,
)
from app.utils.logger import logger


class SummaryService:
    """Service layer calculating executive KPIs across the complete filtered dataset."""

    def __init__(self) -> None:
        self.loader = data_loader
        self.tx_service = transaction_service

    def get_summary(
        self,
        area: Optional[str] = None,
        property_type: Optional[str] = None,
        start_date: Optional[str] = None,
        end_date: Optional[str] = None,
    ) -> SummaryResponse:
        """Calculate executive KPIs and distribution metrics for the filtered dataset.
        
        Semantics:
        - Filters are applied BEFORE any aggregation.
        - Calculations encompass the entire filtered dataset (never just a paginated page).
        - Missing/NaN values in TRANS_VALUE are excluded from monetary aggregates.
        - Currency unit is strictly UAE Dirhams (AED).
        """
        df = self.loader.get_dataframe()

        # Apply filtering matching GET /api/transactions
        filtered_df = self.tx_service.filter_transactions(
            df=df,
            area=area,
            property_type=property_type,
            start_date=start_date,
            end_date=end_date,
        )

        filter_echo: Dict[str, Any] = {
            "area": area,
            "property_type": property_type,
            "start_date": start_date,
            "end_date": end_date,
        }

        # Handle empty filtered results
        if filtered_df.empty:
            kpis = SummaryKPIs(
                transaction_count=0,
                total_transaction_value=0.0,
                median_transaction_value=0.0,
                distinct_areas=0,
                currency="AED",
            )
            return SummaryResponse(
                success=True,
                filters=filter_echo,
                kpis=kpis,
                total_transactions=0,
                total_value_aed=0.0,
                median_value_aed=0.0,
                average_value_aed=0.0,
                distinct_areas=0,
                distinct_property_types=0,
                monthly_activity=[],
                property_type_breakdown=[],
                top_areas=[],
            )

        total_count = len(filtered_df)

        # Monetary value treatment: drop nulls, zeros, or negatives
        val_series = filtered_df["TRANS_VALUE"].dropna() if "TRANS_VALUE" in filtered_df.columns else pd.Series(dtype=float)
        # Exclude zero or invalid values from positive value metrics
        valid_val_series = val_series[val_series > 0]

        total_val = float(valid_val_series.sum()) if not valid_val_series.empty else 0.0
        median_val = float(valid_val_series.median()) if not valid_val_series.empty else 0.0
        avg_val = float(valid_val_series.mean()) if not valid_val_series.empty else 0.0

        distinct_areas_count = (
            int(filtered_df["AREA_EN"].dropna().nunique())
            if "AREA_EN" in filtered_df.columns
            else 0
        )
        distinct_prop_types_count = (
            int(filtered_df["PROP_TYPE_EN"].dropna().nunique())
            if "PROP_TYPE_EN" in filtered_df.columns
            else 0
        )

        kpis = SummaryKPIs(
            transaction_count=total_count,
            total_transaction_value=round(total_val, 2),
            median_transaction_value=round(median_val, 2),
            distinct_areas=distinct_areas_count,
            currency="AED",
        )

        # Monthly activity trend
        monthly_activity: List[MonthlyActivityItem] = []
        if "INSTANCE_DATE" in filtered_df.columns and "TRANS_VALUE" in filtered_df.columns:
            try:
                df_month = filtered_df.copy()
                df_month["MONTH"] = df_month["INSTANCE_DATE"].str.slice(0, 7)
                grouped = (
                    df_month.groupby("MONTH")
                    .agg(count=("TRANS_VALUE", "count"), total_value=("TRANS_VALUE", "sum"))
                    .reset_index()
                    .sort_values(by="MONTH")
                )
                for _, r in grouped.iterrows():
                    m_str = str(r["MONTH"]).strip()
                    if pd.notna(r["MONTH"]) and m_str and m_str != "nan":
                        monthly_activity.append(
                            MonthlyActivityItem(
                                month=m_str,
                                count=int(r["count"]),
                                total_value_aed=round(float(r["total_value"]), 2),
                            )
                        )
            except Exception as exc:
                logger.warning("Failed to aggregate monthly activity in summary: %s", exc)

        # Property classification distribution
        prop_breakdown: List[PropertyTypeBreakdownItem] = []
        if "PROP_TYPE_EN" in filtered_df.columns:
            try:
                counts = filtered_df["PROP_TYPE_EN"].dropna().value_counts()
                for p_type, count in counts.items():
                    prop_breakdown.append(
                        PropertyTypeBreakdownItem(
                            property_type=str(p_type),
                            count=int(count),
                            percentage=round((count / total_count) * 100, 2) if total_count > 0 else 0.0,
                        )
                    )
            except Exception as exc:
                logger.warning("Failed to aggregate property breakdown in summary: %s", exc)

        # Top 10 high-volume areas
        top_areas: List[TopAreaItem] = []
        if "AREA_EN" in filtered_df.columns and "TRANS_VALUE" in filtered_df.columns:
            try:
                area_grp = (
                    filtered_df.groupby("AREA_EN")
                    .agg(
                        count=("TRANS_VALUE", "count"),
                        total_value=("TRANS_VALUE", "sum"),
                        median_value=("TRANS_VALUE", "median"),
                    )
                    .reset_index()
                    .sort_values(by="count", ascending=False)
                    .head(10)
                )
                for _, r in area_grp.iterrows():
                    top_areas.append(
                        TopAreaItem(
                            area=str(r["AREA_EN"]),
                            count=int(r["count"]),
                            total_value_aed=round(float(r["total_value"]), 2),
                            median_value_aed=round(float(r["median_value"]), 2),
                        )
                    )
            except Exception as exc:
                logger.warning("Failed to calculate top areas in summary: %s", exc)

        return SummaryResponse(
            success=True,
            filters=filter_echo,
            kpis=kpis,
            total_transactions=total_count,
            total_value_aed=round(total_val, 2),
            median_value_aed=round(median_val, 2),
            average_value_aed=round(avg_val, 2),
            distinct_areas=distinct_areas_count,
            distinct_property_types=distinct_prop_types_count,
            monthly_activity=monthly_activity,
            property_type_breakdown=prop_breakdown,
            top_areas=top_areas,
        )


summary_service = SummaryService()
