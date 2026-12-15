"""DubaiEstate AI 360 - Summary Route (Week 2 Day 3).

Calculates executive KPIs and distributions across the full filtered dataset.
"""

from typing import Optional
from fastapi import APIRouter, Query, HTTPException, status
from app.schemas.summary import SummaryResponse
from app.services.summary_service import summary_service

router = APIRouter()


@router.get(
    "",
    response_model=SummaryResponse,
    status_code=status.HTTP_200_OK,
    summary="Transaction Summary & KPIs",
    description="Calculate platform KPIs: transaction count, cumulative value, median value, and area count.",
)
@router.get(
    "/",
    response_model=SummaryResponse,
    status_code=status.HTTP_200_OK,
    include_in_schema=False,
)
async def get_summary(
    area: Optional[str] = Query(None, description="Filter summary by community / area"),
    property_type: Optional[str] = Query(None, description="Filter summary by property classification"),
    start_date: Optional[str] = Query(None, description="Start date filter (YYYY-MM-DD)"),
    end_date: Optional[str] = Query(None, description="End date filter (YYYY-MM-DD)"),
) -> SummaryResponse:
    """Calculate executive KPIs across all records matching the filter criteria.
    
    Supports identical filtering semantics to GET /api/transactions.
    Returns HTTP 422 for malformed dates or inverted chronological ranges.
    """
    try:
        return summary_service.get_summary(
            area=area,
            property_type=property_type,
            start_date=start_date,
            end_date=end_date,
        )
    except ValueError as exc:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail=str(exc),
        ) from exc
