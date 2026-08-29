"""
Data Sources & Connectors REST API Router (/api/v1/sources).
"""

from typing import Any, Dict, List, Optional
from fastapi import APIRouter, Depends, Query
from pydantic import BaseModel, Field
from sqlalchemy.ext.asyncio import AsyncSession

from backend.common.types import SourceType, SyncFrequency, UserRole
from backend.gateway.dependencies import get_current_user, get_db, require_roles
from backend.models.auth import User
from backend.services.sources.source_service import SourceService

router = APIRouter(prefix="/sources", tags=["Data Sources & Connectors"])


class CreateSourceDTO(BaseModel):
    name: str = Field(min_length=2)
    source_type: SourceType
    description: Optional[str] = None
    owner: str = "data-engineering"
    connector_config: Optional[Dict[str, Any]] = None
    sync_frequency: Optional[SyncFrequency] = SyncFrequency.DAILY
    cron_expression: Optional[str] = None
    tags: Optional[Dict[str, Any]] = None


@router.get("", response_model=Dict[str, Any])
async def list_sources(
    skip: int = Query(0, ge=0),
    limit: int = Query(50, ge=1, le=100),
    source_type: Optional[str] = None,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """List all registered customer data sources."""
    sources, total = await SourceService.list_sources(db, skip=skip, limit=limit, source_type=source_type)
    return {
        "total": total,
        "items": [
            {
                "id": s.id,
                "name": s.name,
                "source_type": s.source_type,
                "owner": s.owner,
                "is_enabled": s.is_enabled,
                "health_status": s.health_status,
                "last_synced_at": s.last_synced_at.isoformat() if s.last_synced_at else None,
                "created_at": s.created_at.isoformat(),
            }
            for s in sources
        ],
    }


@router.post("", response_model=Dict[str, Any])
async def create_source(
    req: CreateSourceDTO,
    current_user: User = Depends(require_roles(UserRole.PLATFORM_ADMIN, UserRole.DATA_ENGINEER)),
    db: AsyncSession = Depends(get_db),
):
    """Register a new external data source."""
    source = await SourceService.create_source(
        session=db,
        name=req.name,
        source_type=req.source_type,
        description=req.description,
        owner=req.owner,
        connector_config=req.connector_config,
        sync_frequency=req.sync_frequency or SyncFrequency.DAILY,
        cron_expression=req.cron_expression,
        tags=req.tags,
    )
    return {
        "id": source.id,
        "name": source.name,
        "source_type": source.source_type,
        "health_status": source.health_status,
    }


@router.get("/{source_id}", response_model=Dict[str, Any])
async def get_source(
    source_id: str,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Get data source details and connector configuration."""
    source = await SourceService.get_source_by_id(db, source_id)
    return {
        "id": source.id,
        "name": source.name,
        "source_type": source.source_type,
        "description": source.description,
        "owner": source.owner,
        "is_enabled": source.is_enabled,
        "health_status": source.health_status,
        "last_health_check_at": source.last_health_check_at.isoformat() if source.last_health_check_at else None,
        "health_message": source.health_message,
        "schemas_count": len(source.schemas),
    }


@router.post("/{source_id}/test-connection", response_model=Dict[str, Any])
async def test_connection(
    source_id: str,
    current_user: User = Depends(require_roles(UserRole.PLATFORM_ADMIN, UserRole.DATA_ENGINEER)),
    db: AsyncSession = Depends(get_db),
):
    """Run live connection health test for a data source."""
    result = await SourceService.test_source_connection(db, source_id)
    return result.model_dump()


@router.post("/{source_id}/discover-schema", response_model=List[Dict[str, Any]])
async def discover_schema(
    source_id: str,
    current_user: User = Depends(require_roles(UserRole.PLATFORM_ADMIN, UserRole.DATA_ENGINEER)),
    db: AsyncSession = Depends(get_db),
):
    """Execute schema reflection and return discovered tables and columns."""
    schemas = await SourceService.discover_and_save_schema(db, source_id)
    return [
        {
            "id": s.id,
            "entity_name": s.entity_name,
            "fields": [{"name": f.field_name, "type": f.field_type} for f in s.fields],
        }
        for s in schemas
    ]
