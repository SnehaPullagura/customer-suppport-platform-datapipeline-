"""
Enterprise Data Source Management Service.
Handles Data Source CRUD, Credential Vaulting, Connection Health Polling, Schema Discovery, and Schedule Management.
"""

from datetime import datetime, timezone
from typing import Any, Dict, List, Optional, Tuple
from sqlalchemy import func, select, update
from sqlalchemy.ext.asyncio import AsyncSession

from backend.common.exceptions import EntityNotFoundException, ValidationException
from backend.common.logging import logger
from backend.common.types import SourceHealthStatus, SourceType, SyncFrequency
from backend.models.sources import ConnectorConfig, DataSource, SourceField, SourceSchema, SyncSchedule
from backend.services.connectors import ConnectionTestResult, DiscoveredSchema, get_connector


class SourceService:
    """Service layer for registering, testing, and managing external data sources."""

    @staticmethod
    async def create_source(
        session: AsyncSession,
        name: str,
        source_type: SourceType,
        description: Optional[str] = None,
        owner: str = "data-engineering",
        connector_config: Optional[Dict[str, Any]] = None,
        sync_frequency: SyncFrequency = SyncFrequency.DAILY,
        cron_expression: Optional[str] = None,
        tags: Optional[Dict[str, Any]] = None,
    ) -> DataSource:
        """Register a new external data source with connector configuration and sync schedule."""
        clean_name = name.strip()
        existing = await session.execute(select(DataSource).where(DataSource.name == clean_name))
        if existing.scalar_one_or_none():
            raise ValidationException(f"Data source '{clean_name}' already exists.")

        stype_val = source_type.value if isinstance(source_type, SourceType) else str(source_type)
        source = DataSource(
            name=clean_name,
            description=description,
            source_type=stype_val,
            owner=owner,
            is_enabled=True,
            health_status=SourceHealthStatus.UNKNOWN.value,
            tags=tags or {},
        )

        if connector_config:
            conn_cfg = ConnectorConfig(
                connector_type=stype_val,
                host=connector_config.get("host"),
                port=connector_config.get("port"),
                database_name=connector_config.get("database_name"),
                username=connector_config.get("username"),
                encrypted_secret=connector_config.get("password") or connector_config.get("secret_key"),
                base_url=connector_config.get("base_url"),
                endpoint_path=connector_config.get("endpoint_path"),
                auth_type=connector_config.get("auth_type", "NONE"),
                connection_params=connector_config.get("params", {}),
            )
            source.connector_config = conn_cfg

        # Attach schedule
        freq_val = sync_frequency.value if isinstance(sync_frequency, SyncFrequency) else str(sync_frequency)
        schedule = SyncSchedule(
            frequency=freq_val,
            cron_expression=cron_expression,
            is_active=True,
        )
        source.sync_schedule = schedule

        session.add(source)
        await session.flush()
        logger.info(f"Data source created: {source.name} ({source.source_type})", extra={"source_id": source.id})
        return source

    @staticmethod
    async def get_source_by_id(session: AsyncSession, source_id: str) -> DataSource:
        """Retrieve source by ID with loaded connector configuration and schemas."""
        result = await session.execute(select(DataSource).where(DataSource.id == source_id))
        source = result.scalar_one_or_none()
        if not source:
            raise EntityNotFoundException("DataSource", source_id)
        return source

    @staticmethod
    async def list_sources(
        session: AsyncSession,
        skip: int = 0,
        limit: int = 50,
        source_type: Optional[str] = None,
        is_enabled: Optional[bool] = None,
    ) -> Tuple[List[DataSource], int]:
        """List data sources with optional type filtering and total count."""
        query = select(DataSource)
        count_query = select(func.count(DataSource.id))

        if source_type:
            query = query.where(DataSource.source_type == source_type)
            count_query = count_query.where(DataSource.source_type == source_type)
        if is_enabled is not None:
            query = query.where(DataSource.is_enabled == is_enabled)
            count_query = count_query.where(DataSource.is_enabled == is_enabled)

        total_res = await session.execute(count_query)
        total = total_res.scalar() or 0

        sources_res = await session.execute(query.order_by(DataSource.created_at.desc()).offset(skip).limit(limit))
        return list(sources_res.scalars().all()), total

    @staticmethod
    async def test_source_connection(session: AsyncSession, source_id: str) -> ConnectionTestResult:
        """Validate live connection for a data source and update its health status."""
        source = await SourceService.get_source_by_id(session, source_id)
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
                "auth_type": source.connector_config.auth_type,
                **(source.connector_config.connection_params or {}),
            }

        connector = get_connector(source.source_type, cfg_dict)
        await connector.connect()
        test_result = await connector.validate_connection()
        await connector.disconnect()

        # Update source health status
        source.last_health_check_at = datetime.now(timezone.utc)
        source.health_status = SourceHealthStatus.HEALTHY.value if test_result.is_connected else SourceHealthStatus.UNHEALTHY.value
        source.health_message = test_result.message
        await session.flush()

        return test_result

    @staticmethod
    async def discover_and_save_schema(session: AsyncSession, source_id: str) -> List[SourceSchema]:
        """Perform schema discovery on external source and persist discovered schemas and fields."""
        source = await SourceService.get_source_by_id(session, source_id)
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
        discovered_schemas = await connector.discover_schema()
        await connector.disconnect()

        saved_schemas: List[SourceSchema] = []
        for disc in discovered_schemas:
            schema_obj = SourceSchema(
                data_source_id=source.id,
                schema_name=f"{source.name}_{disc.entity_name}",
                entity_name=disc.entity_name,
                raw_schema_definition=disc.model_dump(),
                is_active=True,
            )
            for f in disc.fields:
                field_obj = SourceField(
                    field_name=f.name,
                    field_type=f.data_type,
                    is_nullable=f.is_nullable,
                    is_primary_key=f.is_primary_key,
                    description=f.description,
                )
                schema_obj.fields.append(field_obj)

            session.add(schema_obj)
            saved_schemas.append(schema_obj)

        await session.flush()
        logger.info(f"Discovered and saved {len(saved_schemas)} schemas for source '{source.name}'")
        return saved_schemas

    @staticmethod
    async def delete_source(session: AsyncSession, source_id: str) -> None:
        """Delete data source and associated schemas and configurations."""
        source = await SourceService.get_source_by_id(session, source_id)
        await session.delete(source)
        await session.flush()
        logger.info(f"Data source deleted: {source_id}")
