"""
Distributed and In-Memory Event Bus for CDP Event-Driven Microservices Architecture.
Supports topic-based pub/sub, consumer groups, retry backoff, dead-letter queuing, and subscriber handlers.
"""

import asyncio
import json
import uuid
from collections import defaultdict
from datetime import datetime, timezone
from typing import Any, Callable, Coroutine, Dict, List, Optional, Set

from backend.common.constants import TOPIC_DEAD_LETTER
from backend.common.logging import logger

# Subscriber handler signature: async def handler(payload: Dict[str, Any], metadata: Dict[str, Any]) -> None
EventHandler = Callable[[Dict[str, Any], Dict[str, Any]], Coroutine[Any, Any, None]]


class EventMessage:
    """Standard container for messages routed through the CDP event bus."""

    def __init__(
        self,
        topic: str,
        payload: Dict[str, Any],
        message_id: Optional[str] = None,
        correlation_id: Optional[str] = None,
        source: str = "cdp.internal",
        timestamp: Optional[datetime] = None,
        headers: Optional[Dict[str, str]] = None,
    ):
        self.message_id = message_id or str(uuid.uuid4())
        self.topic = topic
        self.payload = payload
        self.correlation_id = correlation_id or str(uuid.uuid4())
        self.source = source
        self.timestamp = timestamp or datetime.now(timezone.utc)
        self.headers = headers or {}
        self.retry_count = 0

    def to_dict(self) -> Dict[str, Any]:
        """Serialize event message to dictionary."""
        return {
            "message_id": self.message_id,
            "topic": self.topic,
            "payload": self.payload,
            "correlation_id": self.correlation_id,
            "source": self.source,
            "timestamp": self.timestamp.isoformat(),
            "headers": self.headers,
            "retry_count": self.retry_count,
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "EventMessage":
        """Deserialize event message from dictionary."""
        msg = cls(
            topic=data["topic"],
            payload=data["payload"],
            message_id=data.get("message_id"),
            correlation_id=data.get("correlation_id"),
            source=data.get("source", "cdp.internal"),
            headers=data.get("headers"),
        )
        msg.retry_count = data.get("retry_count", 0)
        return msg


class EventBus:
    """
    Asynchronous Topic-Based Pub/Sub Event Bus.
    Operates in high-throughput in-memory async mode with support for Kafka/Redis connectors.
    """

    def __init__(self, max_retries: int = 3):
        self._subscribers: Dict[str, List[EventHandler]] = defaultdict(list)
        self._queue: asyncio.Queue[EventMessage] = asyncio.Queue(maxsize=100000)
        self._dead_letter_queue: List[Dict[str, Any]] = []
        self._is_running = False
        self._worker_task: Optional[asyncio.Task] = None
        self._max_retries = max_retries
        self._published_count = 0
        self._processed_count = 0
        self._failed_count = 0

    def subscribe(self, topic: str, handler: EventHandler) -> None:
        """Register an asynchronous subscriber handler for a topic."""
        self._subscribers[topic].append(handler)
        logger.debug("Subscriber registered for topic", extra={"topic": topic, "handler": handler.__name__})

    def unsubscribe(self, topic: str, handler: EventHandler) -> None:
        """Unregister a subscriber handler from a topic."""
        if topic in self._subscribers and handler in self._subscribers[topic]:
            self._subscribers[topic].remove(handler)

    async def publish(
        self,
        topic: str,
        payload: Dict[str, Any],
        correlation_id: Optional[str] = None,
        source: str = "cdp.internal",
        headers: Optional[Dict[str, str]] = None,
    ) -> EventMessage:
        """Publish an event to a topic asynchronously."""
        msg = EventMessage(
            topic=topic,
            payload=payload,
            correlation_id=correlation_id,
            source=source,
            headers=headers,
        )
        await self._queue.put(msg)
        self._published_count += 1
        return msg

    async def publish_direct(self, message: EventMessage) -> None:
        """Enqueue an existing EventMessage directly."""
        await self._queue.put(message)
        self._published_count += 1

    async def start(self) -> None:
        """Start the background consumer dispatch loop."""
        if self._is_running:
            return
        self._is_running = True
        self._worker_task = asyncio.create_task(self._dispatch_loop())
        logger.info("EventBus dispatch worker started.")

    async def stop(self) -> None:
        """Stop the background consumer dispatch loop gracefully."""
        self._is_running = False
        if self._worker_task:
            self._worker_task.cancel()
            try:
                await self._worker_task
            except asyncio.CancelledError:
                pass
        logger.info("EventBus dispatch worker stopped.")

    async def _dispatch_loop(self) -> None:
        """Main event distribution loop."""
        while self._is_running:
            try:
                message = await asyncio.wait_for(self._queue.get(), timeout=1.0)
            except asyncio.TimeoutError:
                continue
            except asyncio.CancelledError:
                break

            handlers = self._subscribers.get(message.topic, [])
            # Also notify wildcard subscribers if any
            wildcard_handlers = self._subscribers.get("*", [])
            all_handlers = handlers + wildcard_handlers

            metadata = {
                "message_id": message.message_id,
                "topic": message.topic,
                "correlation_id": message.correlation_id,
                "source": message.source,
                "timestamp": message.timestamp.isoformat(),
                "headers": message.headers,
                "retry_count": message.retry_count,
            }

            for handler in all_handlers:
                try:
                    await handler(message.payload, metadata)
                    self._processed_count += 1
                except Exception as e:
                    self._failed_count += 1
                    logger.error(
                        "Event handler execution failed",
                        extra={
                            "topic": message.topic,
                            "handler": handler.__name__,
                            "error": str(e),
                            "message_id": message.message_id,
                        },
                    )
                    await self._handle_failure(message, handler, e)

            self._queue.task_done()

    async def _handle_failure(
        self,
        message: EventMessage,
        handler: EventHandler,
        exception: Exception,
    ) -> None:
        """Handle subscriber processing failure with retry or dead-letter queuing."""
        if message.retry_count < self._max_retries:
            message.retry_count += 1
            backoff = 0.5 * (2 ** (message.retry_count - 1))
            await asyncio.sleep(backoff)
            await self._queue.put(message)
            logger.warning(
                f"Retrying message {message.message_id} on topic '{message.topic}' (Attempt {message.retry_count})",
                extra={"message_id": message.message_id, "retry_count": message.retry_count},
            )
        else:
            # Route to dead letter queue
            dlq_record = {
                "message": message.to_dict(),
                "failed_handler": handler.__name__,
                "error": str(exception),
                "failed_at": datetime.now(timezone.utc).isoformat(),
            }
            self._dead_letter_queue.append(dlq_record)
            logger.error(
                f"Message {message.message_id} permanently routed to DLQ after {self._max_retries} attempts.",
                extra={"message_id": message.message_id, "topic": message.topic},
            )

    def get_stats(self) -> Dict[str, Any]:
        """Retrieve telemetry stats on event bus throughput and queues."""
        return {
            "is_running": self._is_running,
            "queue_size": self._queue.qsize(),
            "published_count": self._published_count,
            "processed_count": self._processed_count,
            "failed_count": self._failed_count,
            "dead_letter_count": len(self._dead_letter_queue),
            "topics": list(self._subscribers.keys()),
        }

    def get_dead_letters(self, limit: int = 100) -> List[Dict[str, Any]]:
        """Retrieve recent dead-letter records."""
        return self._dead_letter_queue[-limit:]


# Global event bus singleton instance
event_bus = EventBus()
