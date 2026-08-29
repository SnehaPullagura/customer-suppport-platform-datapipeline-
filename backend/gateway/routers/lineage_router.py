"""
Data Lineage & Impact Analysis REST API Router (/api/v1/lineage).
"""

from typing import Any, Dict, List, Optional
from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession

from backend.gateway.dependencies import get_current_user, get_db
from backend.models.auth import User
from backend.services.lineage.lineage_service import LineageService

router = APIRouter(prefix="/lineage", tags=["Data Lineage & Traceability"])


@router.get("/graph", response_model=Dict[str, Any])
async def get_lineage_graph(
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Retrieve complete end-to-end dataset DAG lineage graph for UI visualization."""
    graph = await LineageService.get_lineage_graph(db)
    return graph


@router.get("/impact-analysis", response_model=Dict[str, Any])
async def get_impact_analysis(
    source_key: str = Query(..., examples=["source:crm_leads"]),
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Calculate downstream blast radius impact if a specific source or dataset changes."""
    impact = await LineageService.compute_impact_analysis(db, source_key)
    return impact
