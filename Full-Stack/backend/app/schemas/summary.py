"""DubaiEstate AI 360 - Summary Schemas (Week 2 Day 3).

Pydantic models for executive summary analytics, filtered KPIs,
and distribution figures.
"""

from __future__ import annotations

from typing import Dict, Any, Optional, List
from pydantic import BaseModel, Field, ConfigDict

from app.schemas.transaction import (
    MonthlyActivityItem,
    PropertyTypeBreakdownItem,
    TopAreaItem,
)


class SummaryFilters(BaseModel):
    """Echo of active filters applied to the summary calculation."""

    model_config = ConfigDict(populate_by_name=True)

    area: Optional[str] = Field(None, description="Applied community/area filter")
    property_type: Optional[str] = Field(None, description="Applied property type filter")
    start_date: Optional[str] = Field(None, description="Applied start date filter (YYYY-MM-DD)")
    end_date: Optional[str] = Field(None, description="Applied end date filter (YYYY-MM-DD)")


class SummaryKPIs(BaseModel):
    """Core platform KPIs per Week 2 Day 3 specification."""

    model_config = ConfigDict(populate_by_name=True)

    transaction_count: int = Field(..., description="Total count of eligible matching transactions")
    total_transaction_value: float = Field(..., description="Sum of valid transaction values in AED")
    median_transaction_value: float = Field(..., description="Median transaction value in AED")
    distinct_areas: int = Field(..., description="Count of distinct valid communities/areas")
    currency: str = Field("AED", description="Currency unit for monetary values")


class SummaryResponse(BaseModel):
    """Summary API response conforming to Week 2 Day 3 specification."""

    model_config = ConfigDict(populate_by_name=True)

    success: bool = Field(True, description="Request execution status")
    filters: Dict[str, Any] = Field(default_factory=dict, description="Active query filters applied")
    kpis: SummaryKPIs = Field(..., description="Calculated summary key performance indicators")

    # Backward compatibility fields for Week 1 frontend analytics dashboard
    total_transactions: Optional[int] = Field(None, description="Compatible alias for transaction_count")
    total_value_aed: Optional[float] = Field(None, description="Compatible alias for total_transaction_value")
    median_value_aed: Optional[float] = Field(None, description="Compatible alias for median_transaction_value")
    average_value_aed: Optional[float] = Field(None, description="Mean transaction value in AED")
    distinct_areas: Optional[int] = Field(None, description="Compatible alias for distinct_areas")
    distinct_property_types: Optional[int] = Field(None, description="Distinct property type classifications")
    monthly_activity: List[MonthlyActivityItem] = Field(default_factory=list, description="Monthly trend figures")
    property_type_breakdown: List[PropertyTypeBreakdownItem] = Field(default_factory=list, description="Distribution by type")
    top_areas: List[TopAreaItem] = Field(default_factory=list, description="Top 10 highest-volume areas")
