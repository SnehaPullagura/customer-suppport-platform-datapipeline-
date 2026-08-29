"""
Machine Learning & Predictive Intelligence REST API Router (/api/v1/ml).
"""

from typing import Any, Dict, List, Optional
from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from backend.gateway.dependencies import get_current_user, get_db
from backend.models.auth import User
from backend.services.ml.ml_service import MLService

router = APIRouter(prefix="/ml", tags=["AI & Predictive Intelligence"])


@router.get("/score/{customer_id}", response_model=Dict[str, Any])
async def score_customer(
    customer_id: str,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Run full ML inference (Churn Risk, CLV, Recommendations) for a customer."""
    result = await MLService.score_customer_profile(db, customer_id)
    return result
