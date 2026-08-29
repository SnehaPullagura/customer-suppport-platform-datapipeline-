"""
CDP Connector Framework Package.
Factory for instantiating source-specific connectors dynamically.
"""

from typing import Any, Dict
from backend.common.exceptions import ConnectorException
from backend.common.types import SourceType
from backend.services.connectors.base_connector import (
    BaseConnector,
    ConnectionTestResult,
    DiscoveredField,
    DiscoveredSchema,
)
from backend.services.connectors.file_connector import FileConnector
from backend.services.connectors.kafka_connector import KafkaConnector
from backend.services.connectors.rest_connector import RestConnector
from backend.services.connectors.sql_connector import SQLConnector
from backend.services.connectors.webhook_connector import WebhookConnector


def get_connector(source_type: str, config: Dict[str, Any]) -> BaseConnector:
    """Instantiate and return the appropriate connector implementation."""
    stype = source_type.upper()
    if stype in [SourceType.REST_API.value, "REST", "HTTP"]:
        return RestConnector(config)
    elif stype in [SourceType.POSTGRESQL.value, SourceType.MYSQL.value, "SQL", "DATABASE"]:
        return SQLConnector(config)
    elif stype in [SourceType.CSV.value, SourceType.JSON.value, SourceType.OBJECT_STORAGE.value, "FILE", "S3"]:
        return FileConnector(config)
    elif stype in [SourceType.KAFKA.value, "STREAM"]:
        return KafkaConnector(config)
    elif stype in [SourceType.WEBHOOK.value, "HOOK"]:
        return WebhookConnector(config)
    else:
        # Default fallback to REST
        return RestConnector(config)


__all__ = [
    "BaseConnector",
    "DiscoveredField",
    "DiscoveredSchema",
    "ConnectionTestResult",
    "RestConnector",
    "SQLConnector",
    "FileConnector",
    "KafkaConnector",
    "WebhookConnector",
    "get_connector",
]
