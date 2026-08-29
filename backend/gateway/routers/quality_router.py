"""
Data Quality Engine REST API Router (/api/v1/quality).
"""

from typing import Any, Dict, List, Optional
from fastapi import APIRouter, Depends, Query
from pydantic import BaseModel
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from backend.gateway.dependencies import get_current_user, get_db
from backend.models.auth import User
from backend.models.quality import DatasetQualityScore, QualityAnomaly, QualityRule
from backend.services.quality.quality_service import DataQualityEngine

router = APIRouter(prefix="/quality", tags=["Data Quality Intelligence"])


class ProfileDatasetDTO(BaseModel):
    dataset_name: str
    records: List[Dict[str, Any]]
    primary_key_field: Optional[str] = "customer_id"
    expected_fields: Optional[List[str]] = None


@router.get("/scores", response_model=List[Dict[str, Any]])
async def list_quality_scores(
    dataset_name: Optional[str] = None,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """List historical quality evaluation snapshots."""
    query = select(DatasetQualityScore).order_by(DatasetQualityScore.evaluated_at.desc())
    if dataset_name:
        query = query.where(DatasetQualityScore.dataset_name == dataset_name)

    res = await db.execute(query.limit(20))
    scores = list(res.scalars().all())
    return [
        {
            "id": s.id,
            "dataset_name": s.dataset_name,
            "overall_score": s.overall_score,
            "status": s.status,
            "total_records": s.total_records_evaluated,
            "evaluated_at": s.evaluated_at.isoformat(),
        }
        for s in scores
    ]


@router.post("/profile", response_model=Dict[str, Any])
async def profile_dataset_quality(
    req: ProfileDatasetDTO,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Profile records across 6 quality dimensions (Completeness, Accuracy, Validity, Consistency, Uniqueness, Freshness)."""
    snapshot = await DataQualityEngine.profile_dataset(
        session=db,
        dataset_name=req.dataset_name,
        records=req.records,
        primary_key_field=req.primary_key_field or "customer_id",
        expected_fields=req.expected_fields,
    )
    return {
        "snapshot_id": snapshot.id,
        "dataset_name": snapshot.dataset_name,
        "overall_score": snapshot.overall_score,
        "status": snapshot.status,
        "dimension_breakdown": {d.dimension: d.score for d in snapshot.dimension_scores},
    }


@router.get("/anomalies", response_model=List[Dict[str, Any]])
async def list_quality_anomalies(
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """List detected quality degradation anomalies."""
    res = await db.execute(select(QualityAnomaly).order_by(QualityAnomaly.created_at.desc()).limit(50))
    anomalies = list(res.scalars().all())
    return [
        {
            "id": a.id,
            "dataset": a.dataset_name,
            "dimension": a.dimension,
            "metric": a.metric_name,
            "expected": a.expected_value,
            "actual": a.actual_value,
            "deviation_pct": a.deviation_percent,
            "severity": a.severity,
            "is_acknowledged": a.is_acknowledged,
        }
        for a in anomalies
    ]
