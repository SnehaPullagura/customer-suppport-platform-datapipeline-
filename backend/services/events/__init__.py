"""
Customer Event Processing and Collection Package.
"""

from backend.services.events.event_service import EventService, STANDARD_EVENT_SCHEMAS

__all__ = ["EventService", "STANDARD_EVENT_SCHEMAS"]
