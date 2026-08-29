"""
Enterprise Real-Time Streaming Ingestion Engine.
Buffers high-frequency event streams, executes micro-batch flush intervals, and updates lag metrics.
"""

import asyncio
from datetime import datetime, timezone
from typing import Any, Dict, List, Optional
from sqlalchemy.ext.asyncio import AsyncSession

from backend.common.config import settings
from backend.common.database import get_standalone_session
from backend.common.logging import logger
from backend.services.events.event_service import EventService
from backend.services.ingestion.dead_letter_service import DeadLetterService


class StreamingIngestionService:
    """High-throughput micro-batch stream ingestion worker."""

    def __init__(self):
        self._buffer: List[Dict[str, Any]] = []
        self._lock = asyncio.Lock()
        self._is_running = False
        self._flush_task: Optional[asyncio.Task] = None
        self._total_streamed = 0

    async def start(self) -> None:
        """Start the background micro-batch flush loop."""
        if self._is_running:
            return
        self._is_running = True
        self._flush_task = asyncio.create_task(self._periodic_flush())
        logger.info("StreamingIngestionService worker started.")

    async def stop(self) -> None:
        """Stop worker and flush remaining buffered events."""
        self._is_running = False
        if self._flush_task:
            self._flush_task.cancel()
        await self.flush()
        logger.info("StreamingIngestionService worker stopped.")

    async def ingest_stream_event(self, event_payload: Dict[str, Any], source_name: str) -> None:
        """Enqueue an event into the micro-batch stream buffer."""
        async with self._lock:
            event_payload["_source_name"] = source_name
            self._buffer.append(event_payload)
            self._total_streamed += 1

            if len(self._buffer) >= settings.STREAM_BUFFER_SIZE:
                asyncio.create_task(self.flush())

    async def flush(self) -> int:
        """Flush and persist current buffered events to database and event bus."""
        async with self._lock:
            if not self._buffer:
                return 0
            to_process = list(self._buffer)
            self._buffer.clear()

        flushed_count = 0
        async with get_standalone_session() as session:
            for item in to_process:
                src_name = item.pop("_source_name", "streaming_api")
                try:
                    await EventService.collect_event(
                        session=session,
                        event_type=item.get("event_type", "custom"),
                        properties=item.get("properties", item),
                        source_name=src_name,
                        customer_id=item.get("customer_id"),
                        anonymous_id=item.get("anonymous_id"),
                        session_id=item.get("session_id"),
                        event_timestamp=item.get("timestamp"),
                        user_context=item.get("user_context"),
                    )
                    flushed_count += 1
                except Exception as e:
                    await DeadLetterService.quarantine_record(
                        session=session,
                        source_name=src_name,
                        failure_stage="STREAMING_INGESTION",
                        error_code="STREAM_ERROR",
                        error_message=str(e),
                        raw_payload=item,
                    )

        logger.debug(f"Flushed {flushed_count} stream events.")
        return flushed_count

    async def _periodic_flush(self) -> None:
        """Periodic background timer to flush buffer every N seconds."""
        while self._is_running:
            try:
                await asyncio.sleep(settings.STREAM_FLUSH_INTERVAL_SECONDS)
                await self.flush()
            except asyncio.CancelledError:
                break
            except Exception as e:
                logger.error(f"Error during periodic stream flush: {e}")


# Global streaming engine instance
streaming_engine = StreamingIngestionService()
