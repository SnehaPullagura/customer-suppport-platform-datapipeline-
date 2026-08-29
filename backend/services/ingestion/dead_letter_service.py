"""
Dead-Letter Queue (DLQ) Quarantine, Error Analysis, and Reprocessing Service.
Captures malformed payloads, validation rejections, and connector exceptions for diagnostic audit and reprocessing.
"""

from datetime import datetime, timezone
from typing import Any, Dict, List, Optional, Tuple
from sqlalchemy import func, select, update
from sqlalchemy.ext.asyncio import AsyncSession

from backend.common.exceptions import EntityNotFoundException
from backend.common.logging import logger
from backend.models.events import DeadLetterRecord


class DeadLetterService:
    """Service layer for Dead-Letter Queue quarantine and record recovery."""

    @staticmethod
    async def quarantine_record(
        session: AsyncSession,
        source_name: str,
        failure_stage: str,
        error_code: str,
        error_message: str,
        raw_payload: Optional[Dict[str, Any]] = None,
        raw_string: Optional[str] = None,
    ) -> DeadLetterRecord:
        """Isolate a malformed or failed payload into DLQ table."""
        dlq_record = DeadLetterRecord(
            source_name=source_name,
            failure_stage=failure_stage,
            error_code=error_code,
            error_message=error_message,
            raw_payload=raw_payload,
            raw_string=raw_string,
            retry_count=0,
            is_resolved=False,
        )
        session.add(dlq_record)
        await session.flush()
        logger.warning(
            f"Record quarantined to DLQ [{failure_stage}] from '{source_name}': {error_message}",
            extra={"dlq_id": dlq_record.id, "source": source_name, "stage": failure_stage},
        )
        return dlq_record

    @staticmethod
    async def list_quarantined_records(
        session: AsyncSession,
        source_name: Optional[str] = None,
        failure_stage: Optional[str] = None,
        is_resolved: Optional[bool] = False,
        skip: int = 0,
        limit: int = 50,
    ) -> Tuple[List[DeadLetterRecord], int]:
        """List dead-letter quarantine records with filtering."""
        query = select(DeadLetterRecord)
        count_query = select(func.count(DeadLetterRecord.id))

        if source_name:
            query = query.where(DeadLetterRecord.source_name == source_name)
            count_query = count_query.where(DeadLetterRecord.source_name == source_name)
        if failure_stage:
            query = query.where(DeadLetterRecord.failure_stage == failure_stage)
            count_query = count_query.where(DeadLetterRecord.failure_stage == failure_stage)
        if is_resolved is not None:
            query = query.where(DeadLetterRecord.is_resolved == is_resolved)
            count_query = count_query.where(DeadLetterRecord.is_resolved == is_resolved)

        total_res = await session.execute(count_query)
        total = total_res.scalar() or 0

        records_res = await session.execute(
            query.order_by(DeadLetterRecord.created_at.desc()).offset(skip).limit(limit)
        )
        return list(records_res.scalars().all()), total

    @staticmethod
    async def mark_resolved(
        session: AsyncSession,
        dlq_id: str,
        resolution_notes: str,
    ) -> DeadLetterRecord:
        """Mark a dead-letter record as inspected and resolved."""
        result = await session.execute(select(DeadLetterRecord).where(DeadLetterRecord.id == dlq_id))
        record = result.scalar_one_or_none()
        if not record:
            raise EntityNotFoundException("DeadLetterRecord", dlq_id)

        record.is_resolved = True
        record.resolution_notes = resolution_notes
        await session.flush()
        return record
