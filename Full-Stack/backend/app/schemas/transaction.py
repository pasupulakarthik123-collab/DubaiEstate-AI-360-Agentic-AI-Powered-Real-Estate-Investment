"""DubaiEstate AI 360 - Transaction Schemas.

Pydantic models for transaction records, paginated listings, filters,
and dashboard KPI summaries.
"""

from __future__ import annotations

from typing import List, Optional, Dict, Any
from pydantic import BaseModel, Field, ConfigDict


class TransactionItem(BaseModel):
    """Normalized schema representing a single Dubai real estate transaction record."""

    model_config = ConfigDict(populate_by_name=True, from_attributes=True)

    transaction_number: str = Field(..., description="Unique transaction reference number")
    instance_date: Optional[str] = Field(None, description="Date and time of transaction record")
    group_en: Optional[str] = Field(None, description="Transaction group (e.g. Sales, Mortgages)")
    procedure_en: Optional[str] = Field(None, description="Procedure description (e.g. Sell - Pre registration)")
    is_offplan_en: Optional[str] = Field(None, description="Off-plan vs Ready status")
    is_free_hold_en: Optional[str] = Field(None, description="Free Hold eligibility status")
    usage_en: Optional[str] = Field(None, description="Property usage type (e.g. Residential, Commercial)")
    area_en: Optional[str] = Field(None, description="Registered Dubai community / area name")
    prop_type_en: Optional[str] = Field(None, description="High-level property classification (Unit, Building, Land)")
    prop_sb_type_en: Optional[str] = Field(None, description="Property subtype (Flat, Villa, Office, etc.)")
    trans_value: Optional[float] = Field(None, description="Total transaction monetary value in AED")
    procedure_area: Optional[float] = Field(None, description="Procedure floor/plot area in square meters")
    actual_area: Optional[float] = Field(None, description="Actual floor/plot area in square meters")
    rooms_en: Optional[str] = Field(None, description="Room configuration (e.g. 1 B/R, 2 B/R)")
    parking: Optional[float] = Field(None, description="Number of allocated parking bays")
    nearest_metro_en: Optional[str] = Field(None, description="Nearest metro station")
    nearest_mall_en: Optional[str] = Field(None, description="Nearest shopping mall")
    nearest_landmark_en: Optional[str] = Field(None, description="Nearest notable landmark")
    total_buyer: Optional[float] = Field(None, description="Total registered buyers")
    total_seller: Optional[float] = Field(None, description="Total registered sellers")
    master_project_en: Optional[str] = Field(None, description="Master development name")
    project_en: Optional[str] = Field(None, description="Specific project or building name")


class TransactionListResponse(BaseModel):
    """Paginated transaction query response conforming to Week 1 Day 3 specification."""

    success: bool = Field(True, description="Request execution status")
    total: int = Field(..., description="Total matching transaction records count")
    page: int = Field(..., description="Current requested page number (1-based)")
    page_size: int = Field(..., description="Current requested page size")
    total_pages: int = Field(..., description="Total available pages given the page size")
    items: List[TransactionItem] = Field(default_factory=list, description="Array of transaction records")


class MonthlyActivityItem(BaseModel):
    """Monthly transaction count and total value."""

    month: str = Field(..., description="Month in YYYY-MM format")
    count: int = Field(..., description="Total transactions registered in month")
    total_value_aed: float = Field(..., description="Cumulative transaction value in AED")


class PropertyTypeBreakdownItem(BaseModel):
    """Property type aggregate count and percentage."""

    property_type: str = Field(..., description="Property type category")
    count: int = Field(..., description="Total transaction count")
    percentage: float = Field(..., description="Percentage of total transactions")


class TopAreaItem(BaseModel):
    """Top community statistics."""

    area: str = Field(..., description="Community name")
    count: int = Field(..., description="Total transactions in area")
    total_value_aed: float = Field(..., description="Total transaction value in AED")
    median_value_aed: float = Field(..., description="Median transaction value in AED")


class TransactionSummaryResponse(BaseModel):
    """Executive KPI and aggregation summary for the Dashboard Shell (Day 6)."""

    success: bool = Field(True, description="Request execution status")
    total_transactions: int = Field(..., description="Total count of eligible transactions")
    total_value_aed: float = Field(..., description="Sum of valid transaction values in AED")
    median_value_aed: float = Field(..., description="Median transaction value in AED")
    average_value_aed: float = Field(..., description="Mean transaction value in AED")
    distinct_areas: int = Field(..., description="Total distinct valid communities/areas")
    distinct_property_types: int = Field(..., description="Total distinct property classifications")
    monthly_activity: List[MonthlyActivityItem] = Field(default_factory=list, description="Monthly trend figures")
    property_type_breakdown: List[PropertyTypeBreakdownItem] = Field(default_factory=list, description="Distribution by type")
    top_areas: List[TopAreaItem] = Field(default_factory=list, description="Top 10 highest-volume areas")


class TransactionMetadataResponse(BaseModel):
    """Available filter options and dictionary terms."""

    success: bool = Field(True, description="Request execution status")
    areas: List[str] = Field(default_factory=list, description="Alphabetical list of distinct areas")
    property_types: List[str] = Field(default_factory=list, description="List of distinct property types")
    property_subtypes: List[str] = Field(default_factory=list, description="List of distinct property subtypes")
