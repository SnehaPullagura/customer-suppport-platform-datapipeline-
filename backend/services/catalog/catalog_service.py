"""
Enterprise Data Catalog and Business Glossary Service.
Registers data assets, indexes dataset schemas and field classifications, and provides full-text metadata search.
"""

from typing import Any, Dict, List, Optional, Tuple
from sqlalchemy import func, or_, select
from sqlalchemy.ext.asyncio import AsyncSession

from backend.common.exceptions import EntityNotFoundException, ValidationException
from backend.common.logging import logger
from backend.common.types import DataClassification
from backend.models.catalog import (
    CatalogAsset,
    CatalogField,
    ClassificationTag,
    DataDictionaryEntry,
)


class DataCatalogService:
    """Service layer for Data Catalog discovery, schema registration, and business dictionary."""

    @staticmethod
    async def register_asset(
        session: AsyncSession,
        name: str,
        display_name: str,
        source_system: str,
        description: Optional[str] = None,
        asset_type: str = "TABLE",
        owner_team: str = "data-engineering",
        classification: DataClassification = DataClassification.INTERNAL,
        tags: Optional[List[str]] = None,
    ) -> CatalogAsset:
        """Register a new catalog dataset asset."""
        clean_name = name.strip().lower()
        existing = await session.execute(select(CatalogAsset).where(CatalogAsset.name == clean_name))
        if existing.scalar_one_or_none():
            raise ValidationException(f"Catalog asset '{clean_name}' already exists.")

        cls_val = classification.value if isinstance(classification, DataClassification) else str(classification)
        asset = CatalogAsset(
            name=clean_name,
            display_name=display_name.strip(),
            description=description,
            source_system=source_system,
            asset_type=asset_type,
            owner_team=owner_team,
            classification=cls_val,
            tags=tags or [],
        )
        session.add(asset)
        await session.flush()
        logger.info(f"Catalog asset registered: '{asset.name}'")
        return asset

    @staticmethod
    async def add_field_to_asset(
        session: AsyncSession,
        asset_id: str,
        field_name: str,
        data_type: str,
        description: Optional[str] = None,
        is_pii: bool = False,
        classification: DataClassification = DataClassification.INTERNAL,
    ) -> CatalogField:
        """Attach column/field metadata to a catalog asset."""
        cls_val = classification.value if isinstance(classification, DataClassification) else str(classification)
        field = CatalogField(
            asset_id=asset_id,
            field_name=field_name.strip(),
            data_type=data_type,
            description=description,
            is_pii=is_pii,
            classification=cls_val,
        )
        session.add(field)
        await session.flush()
        return field

    @staticmethod
    async def search_catalog(
        session: AsyncSession,
        query_str: Optional[str] = None,
        classification: Optional[str] = None,
        skip: int = 0,
        limit: int = 50,
    ) -> Tuple[List[CatalogAsset], int]:
        """Full-text search across catalog asset names, descriptions, and tags."""
        query = select(CatalogAsset)
        count_query = select(func.count(CatalogAsset.id))

        if query_str:
            term = f"%{query_str.strip()}%"
            filter_clause = or_(
                CatalogAsset.name.ilike(term),
                CatalogAsset.display_name.ilike(term),
                CatalogAsset.description.ilike(term),
                CatalogAsset.source_system.ilike(term),
            )
            query = query.where(filter_clause)
            count_query = count_query.where(filter_clause)

        if classification:
            query = query.where(CatalogAsset.classification == classification)
            count_query = count_query.where(CatalogAsset.classification == classification)

        total_res = await session.execute(count_query)
        total = total_res.scalar() or 0

        assets_res = await session.execute(
            query.order_by(CatalogAsset.name).offset(skip).limit(limit)
        )
        return list(assets_res.scalars().all()), total

    @staticmethod
    async def get_business_glossary(session: AsyncSession) -> List[DataDictionaryEntry]:
        """Fetch all standardized enterprise business dictionary terms."""
        result = await session.execute(select(DataDictionaryEntry).order_by(DataDictionaryEntry.term))
        return list(result.scalars().all())
