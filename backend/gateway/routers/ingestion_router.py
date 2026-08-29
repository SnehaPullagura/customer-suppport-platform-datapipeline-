"""
Ingestion Engine & Dead-Letter Queue REST API Router (/api/v1/ingestion).
"""

from typing import Any, Dict, List, Optional
from fastapi import APIRouter, Depends, Query
from pydantic import BaseModel
from sqlalchemy.ext.asyncio import AsyncSession

from backend.common.types import UserRole
from backend.gateway.dependencies import get_current_user, get_db, require_roles
from backend.models.auth import User
from backend.services.ingestion.batch_ingestion_service import BatchIngestionService
from backend.services.ingestion.dead_letter_service import DeadLetterService
from backend.services.ingestion.streaming_ingestion_service import streaming_engine

router = APIRouter(prefix="/ingestion", tags=["Data Ingestion & DLQ"])


class TriggerBatchIngestRequest(BaseModel):
    source_id: str
    entity_name: str
    incremental_field: Optional[str] = None
    last_checkpoint: Optional[str] = None
    chunk_size: int = 1000


class ResolveDLQRequest(BaseModel):
    notes: str


@router.post("/batch/trigger", response_model=Dict[str, Any])
async def trigger_batch_ingestion(
    req: TriggerBatchIngestRequest,
    current_user: User = Depends(require_roles(UserRole.PLATFORM_ADMIN, UserRole.DATA_ENGINEER)),
    db: AsyncSession = Depends(get_db),
):
    """Trigger a batch data extraction and ingestion job."""
    result = await BatchIngestionService.run_batch_ingestion_job(
        session=db,
        source_id=req.source_id,
        entity_name=req.entity_name,
        incremental_field=req.incremental_field,
        last_checkpoint=req.last_checkpoint,
        chunk_size=req.chunk_size,
    )
    return result


@router.post("/stream", response_model=Dict[str, str])
async def ingest_stream(
    event: Dict[str, Any],
    source_name: str = Query("streaming_api"),
):
    """Enqueue event directly into the streaming buffer."""
    await streaming_engine.ingest_stream_event(event, source_name=source_name)
    return {"status": "enqueued"}


@router.get("/dlq", response_model=Dict[str, Any])
async def list_dlq_records(
    source_name: Optional[str] = None,
    failure_stage: Optional[str] = None,
    is_resolved: Optional[bool] = False,
    skip: int = Query(0, ge=0),
    limit: int = Query(50, ge=1, le=100),
    current_user: User = Depends(require_roles(UserRole.PLATFORM_ADMIN, UserRole.DATA_ENGINEER)),
    db: AsyncSession = Depends(get_db),
):
    """List quarantined dead-letter records."""
    records, total = await DeadLetterService.list_quarantined_records(
        session=db,
        source_name=source_name,
        failure_stage=failure_stage,
        is_resolved=is_resolved,
        skip=skip,
        limit=limit,
    )
    return {
        "total": total,
        "items": [
            {
                "id": r.id,
                "source": r.source_name,
                "stage": r.failure_stage,
                "error_code": r.error_code,
                "error_message": r.error_message,
                "is_resolved": r.is_resolved,
                "created_at": r.created_at.isoformat(),
                "payload": r.raw_payload,
            }
            for r in records
        ],
    }


@router.post("/dlq/{dlq_id}/resolve", response_model=Dict[str, Any])
async def resolve_dlq_record(
    dlq_id: str,
    req: ResolveDLQRequest,
    current_user: User = Depends(require_roles(UserRole.PLATFORM_ADMIN, UserRole.DATA_ENGINEER)),
    db: AsyncSession = Depends(get_db),
):
    """Mark a DLQ quarantine record as resolved."""
    record = await DeadLetterService.mark_resolved(db, dlq_id, req.notes)
    return {"id": record.id, "is_resolved": record.is_resolved, "notes": record.resolution_notes}
