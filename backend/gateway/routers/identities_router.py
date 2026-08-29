"""
Identity Resolution & Identity Graph REST API Router (/api/v1/identities).
"""

from typing import Any, Dict, List, Optional
from fastapi import APIRouter, Depends
from pydantic import BaseModel, Field
from sqlalchemy.ext.asyncio import AsyncSession

from backend.common.types import UserRole
from backend.gateway.dependencies import get_current_user, get_db, require_roles
from backend.models.auth import User
from backend.services.identity_graph.identity_graph_service import IdentityGraphService
from backend.services.identity_resolution.matching_engine import IdentityMatchingEngine

router = APIRouter(prefix="/identities", tags=["Identity Resolution & Graph"])


class ResolveIdentityDTO(BaseModel):
    identifiers: List[Dict[str, str]] = Field(
        ...,
        examples=[
            [
                {"type": "EMAIL", "value": "john.doe@example.com"},
                {"type": "PHONE", "value": "+1-555-0123"},
                {"type": "DEVICE_ID", "value": "dev_abc123"},
            ]
        ],
    )
    source_system: str = "web_portal"


class MergeIdentityDTO(BaseModel):
    surviving_customer_id: str
    absorbed_customer_id: str
    reason: str


class CompareIdentifiersDTO(BaseModel):
    record_a: Dict[str, Any]
    record_b: Dict[str, Any]


@router.post("/resolve", response_model=Dict[str, Any])
async def resolve_identity(
    req: ResolveIdentityDTO,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Resolve customer identifiers into a canonical unified customer ID."""
    unified_id, nodes = await IdentityGraphService.resolve_identity(
        session=db,
        incoming_identifiers=req.identifiers,
        source_system=req.source_system,
    )
    return {
        "unified_customer_id": unified_id,
        "resolved_nodes_count": len(nodes),
        "nodes": [
            {
                "id": n.id,
                "type": n.identifier_type,
                "value": n.identifier_value,
                "confidence": n.confidence_score,
            }
            for n in nodes
        ],
    }


@router.get("/{customer_id}/graph", response_model=Dict[str, Any])
async def get_identity_graph(
    customer_id: str,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Retrieve node-link Identity Graph visualization JSON."""
    graph_vis = await IdentityGraphService.get_customer_graph_visualization(db, customer_id)
    return graph_vis


@router.get("/{customer_id}/explainability", response_model=List[Dict[str, Any]])
async def get_explainability(
    customer_id: str,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Retrieve explainable resolution audit history for why identifiers were linked."""
    records = await IdentityGraphService.get_explainability_history(db, customer_id)
    return [
        {
            "id": r.id,
            "identifier_a": r.identifier_a,
            "identifier_b": r.identifier_b,
            "strategy": r.strategy_applied,
            "score": r.calculated_score,
            "explanation": r.explanation_summary,
            "breakdown": r.matching_breakdown,
            "created_at": r.created_at.isoformat(),
        }
        for r in records
    ]


@router.post("/merge", response_model=Dict[str, Any])
async def merge_identities(
    req: MergeIdentityDTO,
    current_user: User = Depends(require_roles(UserRole.PLATFORM_ADMIN, UserRole.DATA_ENGINEER)),
    db: AsyncSession = Depends(get_db),
):
    """Manually merge two customer identity profiles."""
    merge_log = await IdentityGraphService.merge_customer_identities(
        session=db,
        surviving_customer_id=req.surviving_customer_id,
        absorbed_customer_id=req.absorbed_customer_id,
        reason=req.reason,
        merged_by=current_user.email,
    )
    return {
        "status": "success",
        "merge_id": merge_log.id,
        "surviving_customer_id": merge_log.surviving_customer_id,
        "absorbed_customer_id": merge_log.absorbed_customer_id,
    }


@router.post("/compare", response_model=Dict[str, Any])
async def compare_identities(
    req: CompareIdentifiersDTO,
    current_user: User = Depends(get_current_user),
):
    """Evaluate deterministic and probabilistic matching confidence between two arbitrary records."""
    match_result = IdentityMatchingEngine.match_records(req.record_a, req.record_b)
    return match_result.model_dump()
