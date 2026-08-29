"""
Data Catalog & Business Glossary REST API Router (/api/v1/catalog).
"""

from typing import Any, Dict, List, Optional
from fastapi import APIRouter, Depends, Query
from pydantic import BaseModel, Field
from sqlalchemy.ext.asyncio import AsyncSession

from backend.common.types import DataClassification, UserRole
from backend.gateway.dependencies import get_current_user, get_db, require_roles
from backend.models.auth import User
from backend.services.catalog.catalog_service import DataCatalogService

router = APIRouter(prefix="/catalog", tags=["Data Catalog & Governance"])


class RegisterAssetDTO(BaseModel):
    name: str = Field(min_length=2)
    display_name: str
    source_system: str
    description: Optional[str] = None
    asset_type: Optional[str] = "TABLE"
    classification: Optional[DataClassification] = DataClassification.INTERNAL
    tags: Optional[List[str]] = None


@router.get("", response_model=Dict[str, Any])
async def search_data_catalog(
    q: Optional[str] = None,
    classification: Optional[str] = None,
    skip: int = Query(0, ge=0),
    limit: int = Query(50, ge=1, le=100),
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Search registered data assets in the catalog."""
    assets, total = await DataCatalogService.search_catalog(
        session=db,
        query_str=q,
        classification=classification,
        skip=skip,
        limit=limit,
    )
    return {
        "total": total,
        "items": [
            {
                "id": a.id,
                "name": a.name,
                "display_name": a.display_name,
                "description": a.description,
                "source": a.source_system,
                "type": a.asset_type,
                "classification": a.classification,
                "quality_score": a.quality_score,
                "fields_count": len(a.fields),
            }
            for a in assets
        ],
    }


@router.post("", response_model=Dict[str, Any])
async def register_catalog_asset(
    req: RegisterAssetDTO,
    current_user: User = Depends(require_roles(UserRole.PLATFORM_ADMIN, UserRole.DATA_ENGINEER)),
    db: AsyncSession = Depends(get_db),
):
    """Register a new dataset asset in the catalog."""
    asset = await DataCatalogService.register_asset(
        session=db,
        name=req.name,
        display_name=req.display_name,
        source_system=req.source_system,
        description=req.description,
        asset_type=req.asset_type or "TABLE",
        classification=req.classification or DataClassification.INTERNAL,
        tags=req.tags,
    )
    return {"id": asset.id, "name": asset.name, "display_name": asset.display_name}


@router.get("/glossary", response_model=List[Dict[str, Any]])
async def get_data_dictionary(
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """List business glossary dictionary terms."""
    terms = await DataCatalogService.get_business_glossary(db)
    return [
        {
            "id": t.id,
            "term": t.term,
            "business_definition": t.business_definition,
            "technical_calculation": t.technical_calculation,
            "domain": t.domain,
        }
        for t in terms
    ]
