"""
Abstract Base Connector Interface for CDP Extensible Connector Framework.
All data source connectors (REST, PostgreSQL, MySQL, CSV, JSON, Kafka, Webhook, S3) implement this contract.
"""

from abc import ABC, abstractmethod
from typing import Any, AsyncGenerator, Dict, List, Optional
from pydantic import BaseModel, Field


class DiscoveredField(BaseModel):
    """Field schema discovered from an external data source."""
    name: str
    data_type: str  # string, integer, float, boolean, datetime, json, bytes
    is_nullable: bool = True
    is_primary_key: bool = False
    sample_value: Optional[Any] = None
    description: Optional[str] = None


class DiscoveredSchema(BaseModel):
    """Schema entity discovered from an external data source (table, collection, stream, endpoint)."""
    entity_name: str
    fields: List[DiscoveredField] = Field(default_factory=list)
    record_count_estimate: Optional[int] = None
    primary_key: Optional[str] = None


class ConnectionTestResult(BaseModel):
    """Result of a connector health / connectivity verification check."""
    is_connected: bool
    latency_ms: int
    message: str
    details: Dict[str, Any] = Field(default_factory=dict)


class BaseConnector(ABC):
    """
    Standard interface that every CDP Connector must implement.
    Allows dynamic plug-and-play ingestion without modifying core pipeline orchestration.
    """

    def __init__(self, config: Dict[str, Any]):
        self.config = config
        self._is_connected = False

    @abstractmethod
    async def connect(self) -> None:
        """Establish connection or session to external data source."""
        pass

    @abstractmethod
    async def authenticate(self) -> bool:
        """Verify authentication credentials (API token, OAuth2, Database credentials)."""
        pass

    @abstractmethod
    async def validate_connection(self) -> ConnectionTestResult:
        """Perform end-to-end health test and measure round-trip latency."""
        pass

    @abstractmethod
    async def discover_schema(self, entity_name: Optional[str] = None) -> List[DiscoveredSchema]:
        """Inspect source metadata and return discovered field types and constraints."""
        pass

    @abstractmethod
    async def extract(
        self,
        entity_name: str,
        incremental_field: Optional[str] = None,
        last_checkpoint: Optional[Any] = None,
        batch_size: int = 1000,
    ) -> AsyncGenerator[List[Dict[str, Any]], None]:
        """
        Yield extracted records in chunks of `batch_size`.
        Supports incremental extraction based on `incremental_field` and `last_checkpoint`.
        """
        pass

    @abstractmethod
    async def disconnect(self) -> None:
        """Close connections, release sockets, and clean up temporary state."""
        pass
