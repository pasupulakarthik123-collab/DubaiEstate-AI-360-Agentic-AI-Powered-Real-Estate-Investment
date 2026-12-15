"""DubaiEstate AI 360 - Transaction Service.

Business logic layer providing dataset filtering, deterministic pagination,
KPI aggregation, and metadata exploration for real estate transactions.
"""

from __future__ import annotations

import math
from datetime import datetime
from typing import Optional, List, Dict, Any, Tuple
import numpy as np
import pandas as pd

from app.utils.data_loader import data_loader
from app.schemas.transaction import (
    TransactionItem,
    TransactionListResponse,
    TransactionSummaryResponse,
    TransactionMetadataResponse,
    MonthlyActivityItem,
    PropertyTypeBreakdownItem,
    TopAreaItem,
)
from app.utils.logger import logger


class TransactionService:
    """Service encapsulating all transaction query and analytics logic."""

    def __init__(self) -> None:
        self.loader = data_loader

    def _validate_date(self, date_str: str, param_name: str) -> datetime:
        """Validate YYYY-MM-DD date string format and validity."""
        try:
            return datetime.strptime(date_str, "%Y-%m-%d")
        except ValueError as exc:
            raise ValueError(
                f"Invalid date format for '{param_name}': '{date_str}'. Expected format is YYYY-MM-DD."
            ) from exc

    def filter_transactions(
        self,
        df: pd.DataFrame,
        area: Optional[str] = None,
        property_type: Optional[str] = None,
        start_date: Optional[str] = None,
        end_date: Optional[str] = None,
        min_value: Optional[float] = None,
        max_value: Optional[float] = None,
    ) -> pd.DataFrame:
        """Apply combined filter criteria to dataframe before pagination."""
        if df.empty:
            return df

        filtered = df

        # Date validations
        start_dt = None
        end_dt = None
        if start_date:
            start_dt = self._validate_date(start_date.strip(), "start_date")
        if end_date:
            end_dt = self._validate_date(end_date.strip(), "end_date")

        if start_dt and end_dt and start_dt > end_dt:
            raise ValueError("start_date cannot be chronologically after end_date.")

        # Filter by start_date
        if start_date:
            clean_start = start_date.strip()
            if "DATE_ONLY" in filtered.columns:
                filtered = filtered[filtered["DATE_ONLY"] >= clean_start]
            elif "INSTANCE_DATE" in filtered.columns:
                filtered = filtered[filtered["INSTANCE_DATE"] >= f"{clean_start} 00:00:00"]

        # Filter by end_date
        if end_date:
            clean_end = end_date.strip()
            if "DATE_ONLY" in filtered.columns:
                filtered = filtered[filtered["DATE_ONLY"] <= clean_end]
            elif "INSTANCE_DATE" in filtered.columns:
                filtered = filtered[filtered["INSTANCE_DATE"] <= f"{clean_end} 23:59:59"]

        # Filter by Area (case-insensitive substring or exact match)
        if area:
            clean_area = area.strip()
            if "AREA_EN" in filtered.columns:
                mask = filtered["AREA_EN"].astype(str).str.contains(clean_area, case=False, na=False)
                filtered = filtered[mask]

        # Filter by Property Type / Subtype
        if property_type:
            clean_type = property_type.strip().lower()
            masks = []
            if "PROP_TYPE_EN" in filtered.columns:
                masks.append(filtered["PROP_TYPE_EN"].astype(str).str.lower() == clean_type)
            if "PROP_SB_TYPE_EN" in filtered.columns:
                masks.append(filtered["PROP_SB_TYPE_EN"].astype(str).str.lower() == clean_type)

            if len(masks) == 2:
                filtered = filtered[masks[0] | masks[1]]
            elif len(masks) == 1:
                filtered = filtered[masks[0]]

        # Monetary value filters
        if min_value is not None and "TRANS_VALUE" in filtered.columns:
            filtered = filtered[filtered["TRANS_VALUE"] >= min_value]

        if max_value is not None and "TRANS_VALUE" in filtered.columns:
            filtered = filtered[filtered["TRANS_VALUE"] <= max_value]

        return filtered

    def _row_to_item(self, row: pd.Series) -> TransactionItem:
        """Convert a single pandas Series into a validated TransactionItem."""

        def safe_str(val: Any) -> Optional[str]:
            if pd.isna(val) or val is None:
                return None
            s = str(val).strip()
            return None if s.lower() in ("nan", "none", "null", "") else s

        def safe_float(val: Any) -> Optional[float]:
            if pd.isna(val) or val is None:
                return None
            try:
                f = float(val)
                return None if math.isnan(f) else round(f, 2)
            except (ValueError, TypeError):
                return None

        return TransactionItem(
            transaction_number=str(row.get("TRANSACTION_NUMBER", "")),
            instance_date=safe_str(row.get("INSTANCE_DATE")),
            group_en=safe_str(row.get("GROUP_EN")),
            procedure_en=safe_str(row.get("PROCEDURE_EN")),
            is_offplan_en=safe_str(row.get("IS_OFFPLAN_EN")),
            is_free_hold_en=safe_str(row.get("IS_FREE_HOLD_EN")),
            usage_en=safe_str(row.get("USAGE_EN")),
            area_en=safe_str(row.get("AREA_EN")),
            prop_type_en=safe_str(row.get("PROP_TYPE_EN")),
            prop_sb_type_en=safe_str(row.get("PROP_SB_TYPE_EN")),
            trans_value=safe_float(row.get("TRANS_VALUE")),
            procedure_area=safe_float(row.get("PROCEDURE_AREA")),
            actual_area=safe_float(row.get("ACTUAL_AREA")),
            rooms_en=safe_str(row.get("ROOMS_EN")),
            parking=safe_float(row.get("PARKING")),
            nearest_metro_en=safe_str(row.get("NEAREST_METRO_EN")),
            nearest_mall_en=safe_str(row.get("NEAREST_MALL_EN")),
            nearest_landmark_en=safe_str(row.get("NEAREST_LANDMARK_EN")),
            total_buyer=safe_float(row.get("TOTAL_BUYER")),
            total_seller=safe_float(row.get("TOTAL_SELLER")),
            master_project_en=safe_str(row.get("MASTER_PROJECT_EN")),
            project_en=safe_str(row.get("PROJECT_EN")),
        )

    def list_transactions(
        self,
        page: int = 1,
        page_size: int = 20,
        area: Optional[str] = None,
        property_type: Optional[str] = None,
        start_date: Optional[str] = None,
        end_date: Optional[str] = None,
        min_value: Optional[float] = None,
        max_value: Optional[float] = None,
    ) -> TransactionListResponse:
        """Fetch filtered and paginated transaction records."""
        df = self.loader.get_dataframe()
        filtered_df = self.filter_transactions(
            df=df,
            area=area,
            property_type=property_type,
            start_date=start_date,
            end_date=end_date,
            min_value=min_value,
            max_value=max_value,
        )

        total = len(filtered_df)
        total_pages = math.ceil(total / page_size) if total > 0 else 0

        # Boundary checks for pagination
        start_idx = (page - 1) * page_size
        end_idx = start_idx + page_size

        if start_idx >= total or total == 0:
            paged_items: List[TransactionItem] = []
        else:
            slice_df = filtered_df.iloc[start_idx:end_idx]
            paged_items = [self._row_to_item(row) for _, row in slice_df.iterrows()]

        return TransactionListResponse(
            success=True,
            total=total,
            page=page,
            page_size=page_size,
            total_pages=total_pages,
            items=paged_items,
        )

    def get_summary(self) -> TransactionSummaryResponse:
        """Calculate executive KPIs and aggregate distributions from active dataset."""
        df = self.loader.get_dataframe()

        if df.empty:
            return TransactionSummaryResponse(
                success=True,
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

        total_tx = len(df)
        val_series = df["TRANS_VALUE"].dropna() if "TRANS_VALUE" in df.columns else pd.Series(dtype=float)

        total_val = float(val_series.sum()) if not val_series.empty else 0.0
        median_val = float(val_series.median()) if not val_series.empty else 0.0
        avg_val = float(val_series.mean()) if not val_series.empty else 0.0

        distinct_areas = int(df["AREA_EN"].dropna().nunique()) if "AREA_EN" in df.columns else 0
        distinct_prop_types = int(df["PROP_TYPE_EN"].dropna().nunique()) if "PROP_TYPE_EN" in df.columns else 0

        # Monthly activity
        monthly_activity: List[MonthlyActivityItem] = []
        if "INSTANCE_DATE" in df.columns and "TRANS_VALUE" in df.columns:
            try:
                df_month = df.copy()
                df_month["MONTH"] = df_month["INSTANCE_DATE"].str.slice(0, 7)
                grouped = (
                    df_month.groupby("MONTH")
                    .agg(count=("TRANS_VALUE", "count"), total_value=("TRANS_VALUE", "sum"))
                    .reset_index()
                    .sort_values(by="MONTH")
                )
                for _, r in grouped.iterrows():
                    if pd.notna(r["MONTH"]) and str(r["MONTH"]).strip() and str(r["MONTH"]) != "nan":
                        monthly_activity.append(
                            MonthlyActivityItem(
                                month=str(r["MONTH"]),
                                count=int(r["count"]),
                                total_value_aed=round(float(r["total_value"]), 2),
                            )
                        )
            except Exception as exc:
                logger.warning("Failed to aggregate monthly activity: %s", exc)

        # Property type breakdown
        prop_breakdown: List[PropertyTypeBreakdownItem] = []
        if "PROP_TYPE_EN" in df.columns:
            try:
                counts = df["PROP_TYPE_EN"].dropna().value_counts()
                for p_type, count in counts.items():
                    prop_breakdown.append(
                        PropertyTypeBreakdownItem(
                            property_type=str(p_type),
                            count=int(count),
                            percentage=round((count / total_tx) * 100, 2) if total_tx > 0 else 0.0,
                        )
                    )
            except Exception as exc:
                logger.warning("Failed to calculate property type breakdown: %s", exc)

        # Top areas
        top_areas: List[TopAreaItem] = []
        if "AREA_EN" in df.columns and "TRANS_VALUE" in df.columns:
            try:
                area_grp = (
                    df.groupby("AREA_EN")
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
                logger.warning("Failed to calculate top areas: %s", exc)

        return TransactionSummaryResponse(
            success=True,
            total_transactions=total_tx,
            total_value_aed=round(total_val, 2),
            median_value_aed=round(median_val, 2),
            average_value_aed=round(avg_val, 2),
            distinct_areas=distinct_areas,
            distinct_property_types=distinct_prop_types,
            monthly_activity=monthly_activity,
            property_type_breakdown=prop_breakdown,
            top_areas=top_areas,
        )

    def get_metadata(self) -> TransactionMetadataResponse:
        """Extract alphabetical lists of distinct areas and property classifications."""
        df = self.loader.get_dataframe()
        areas: List[str] = []
        p_types: List[str] = []
        p_subtypes: List[str] = []

        if not df.empty:
            if "AREA_EN" in df.columns:
                areas = sorted([str(x) for x in df["AREA_EN"].dropna().unique() if str(x).strip()])
            if "PROP_TYPE_EN" in df.columns:
                p_types = sorted([str(x) for x in df["PROP_TYPE_EN"].dropna().unique() if str(x).strip()])
            if "PROP_SB_TYPE_EN" in df.columns:
                p_subtypes = sorted([str(x) for x in df["PROP_SB_TYPE_EN"].dropna().unique() if str(x).strip()])

        return TransactionMetadataResponse(
            success=True,
            areas=areas,
            property_types=p_types,
            property_subtypes=p_subtypes,
        )


transaction_service = TransactionService()
