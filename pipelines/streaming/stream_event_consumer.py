"""
Real-Time Event Stream Consumer & Processor.
Subscribes to incoming events on the CDP event bus:
- Processes real-time dynamic segment triggers
- Updates customer journey timeline
- Detects immediate cart abandonment & triggers real-time activation
"""

import asyncio
import os
import sys

# Add workspace to sys.path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "../..")))

from backend.common.constants import TOPIC_EVENTS_INGESTED
from backend.common.database import get_standalone_session, init_db
from backend.common.event_bus import event_bus
from backend.common.logging import logger
from backend.services.segmentation.segmentation_engine import SegmentationEngine


async def handle_incoming_event(payload: dict, metadata: dict) -> None:
    """Subscriber handler for real-time customer events."""
    event_type = payload.get("event_type")
    customer_id = payload.get("customer_id")

    logger.info(
        f"Stream Consumer processing: [{event_type}] for customer '{customer_id}'",
        extra={"event_id": payload.get("event_id"), "source": metadata.get("source")},
    )

    async with get_standalone_session() as session:
        # Evaluate real-time segment membership changes
        affected_segs = await SegmentationEngine.evaluate_realtime_event_trigger(session, payload)
        if affected_segs:
            logger.info(
                f"Customer '{customer_id}' dynamically added/removed from segments: {affected_segs}"
            )


async def main():
    """Start standalone stream event subscriber."""
    logger.info("Initializing Streaming Event Consumer...")
    await init_db()
    await event_bus.start()

    # Register subscriber
    event_bus.subscribe(TOPIC_EVENTS_INGESTED, handle_incoming_event)
    logger.info(f"Subscribed to topic '{TOPIC_EVENTS_INGESTED}'. Waiting for real-time events...")

    try:
        while True:
            await asyncio.sleep(1)
    except (KeyboardInterrupt, asyncio.CancelledError):
        logger.info("Stopping Streaming Consumer...")
        await event_bus.stop()


if __name__ == "__main__":
    asyncio.run(main())
