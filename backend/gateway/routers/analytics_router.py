"""
Analytics & Reporting REST API Router (/api/v1/analytics).
"""

from typing import Any, Dict, List, Optional
from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession

from backend.gateway.dependencies import get_current_user, get_db
from backend.models.auth import User
from backend.services.analytics.analytics_service import AnalyticsService

router = APIRouter(prefix="/analytics", tags=["Customer & Platform Analytics"])


@router.get("/overview", response_model=Dict[str, Any])
async def get_overview_kpis(
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Retrieve high-level platform KPI dashboard metrics."""
    overview = await AnalyticsService.get_platform_overview_metrics(db)
    return overview


@router.get("/cohorts/retention", response_model=Dict[str, Any])
async def get_retention_cohorts(
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Calculate customer retention cohort matrix."""
    cohort_data = await AnalyticsService.compute_cohort_retention(db)
    return cohort_data


@router.get("/funnels/conversion", response_model=Dict[str, Any])
async def get_conversion_funnel(
    window_hours: int = Query(24, ge=1, le=720),
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Calculate multi-step customer purchase conversion funnel."""
    funnel = await AnalyticsService.analyze_funnel(
        session=db,
        funnel_name="E-Commerce Core Conversion Funnel",
        steps=["page_view", "product_view", "add_to_cart", "checkout_started", "purchase"],
        window_hours=window_hours,
    )
    return funnel
