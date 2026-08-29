"""
Enterprise Batch Ingestion Engine.
Manages batch extraction jobs from files, databases, and REST APIs, chunked extraction, checkpoint persistence, and throughput metric calculation.
"""

import time
import uuid
from datetime import datetime, timezone
from typing import Any, Dict, List, Optional
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from backend.common.exceptions import ConnectorException
from backend.common.logging import logger
from backend.models.events import EventIngestionLog
from backend.models.sources import DataSource
from backend.services.connectors import get_connector
from backend.services.events.event_service import EventService
from backend.services.ingestion.dead_letter_service import DeadLetterService
from backend.services.sources.source_service import SourceService


class BatchIngestionService:
    """Orchestrates batch data extraction and ingestion runs."""

    @staticmethod
    async def run_batch_ingestion_job(
        session: AsyncSession,
        source_id: str,
        entity_name: str,
        incremental_field: Optional[str] = None,
        last_checkpoint: Optional[Any] = None,
        chunk_size: int = 1000,
    ) -> Dict[str, Any]:
        """Execute a full or incremental batch extraction job."""
        source = await SourceService.get_source_by_id(session, source_id)
        batch_id = f"batch_{uuid.uuid4().hex[:12]}"
        start_time = time.perf_counter()

        cfg_dict: Dict[str, Any] = {}
        if source.connector_config:
            cfg_dict = {
                "base_url": source.connector_config.base_url,
                "endpoint_path": source.connector_config.endpoint_path,
                "host": source.connector_config.host,
                "port": source.connector_config.port,
                "database_name": source.connector_config.database_name,
                "username": source.connector_config.username,
                "password": source.connector_config.encrypted_secret,
                **(source.connector_config.connection_params or {}),
            }

        connector = get_connector(source.source_type, cfg_dict)
        await connector.connect()

        total_received = 0
        total_validated = 0
        total_rejected = 0
        max_checkpoint = last_checkpoint

        try:
            async for chunk in connector.extract(
                entity_name=entity_name,
                incremental_field=incremental_field,
                last_checkpoint=last_checkpoint,
                batch_size=chunk_size,
            ):
                total_received += len(chunk)
                for record in chunk:
                    try:
                        # Extract event type or default
                        evt_type = record.get("event_type") or "batch_record"
                        cust_id = record.get("customer_id") or record.get("email") or record.get("id")
                        
                        await EventService.collect_event(
                            session=session,
                            event_type=evt_type,
                            properties=record,
                            source_name=source.name,
                            customer_id=str(cust_id) if cust_id else None,
                        )
                        total_validated += 1

                        if incremental_field and incremental_field in record:
                            val = record[incremental_field]
                            if max_checkpoint is None or val > max_checkpoint:
                                max_checkpoint = val
                    except Exception as rec_err:
                        total_rejected += 1
                        await DeadLetterService.quarantine_record(
                            session=session,
                            source_name=source.name,
                            failure_stage="BATCH_INGESTION",
                            error_code="VALIDATION_FAILED",
                            error_message=str(rec_err),
                            raw_payload=record,
                        )

            await connector.disconnect()
            duration_ms = int((time.perf_counter() - start_time) * 1000)

            # Record Ingestion Log
            ingest_log = EventIngestionLog(
                batch_id=batch_id,
                source_name=source.name,
                mode="BATCH",
                records_received=total_received,
                records_validated=total_validated,
                records_rejected=total_rejected,
                duration_ms=duration_ms,
                status="COMPLETED" if total_rejected == 0 else "COMPLETED_WITH_ERRORS",
            )
            session.add(ingest_log)

            # Update source last synced timestamp
            source.last_synced_at = datetime.now(timezone.utc)
            await session.flush()

            logger.info(
                f"Batch ingestion completed for '{source.name}' ({entity_name}): {total_validated} ok, {total_rejected} errors",
                extra={"batch_id": batch_id, "duration_ms": duration_ms},
            )

            return {
                "batch_id": batch_id,
                "status": ingest_log.status,
                "records_received": total_received,
                "records_validated": total_validated,
                "records_rejected": total_rejected,
                "duration_ms": duration_ms,
                "new_checkpoint": max_checkpoint,
            }

        except Exception as job_err:
            await connector.disconnect()
            duration_ms = int((time.perf_counter() - start_time) * 1000)
            ingest_log = EventIngestionLog(
                batch_id=batch_id,
                source_name=source.name,
                mode="BATCH",
                records_received=total_received,
                records_validated=total_validated,
                records_rejected=total_rejected,
                duration_ms=duration_ms,
                status="FAILED",
                error_summary=str(job_err),
            )
            session.add(ingest_log)
            await session.flush()
            raise ConnectorException(source.source_type, f"Batch job execution failed: {str(job_err)}")
