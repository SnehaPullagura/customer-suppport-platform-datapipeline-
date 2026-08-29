"""
FastAPI REST API Routers Package.
"""

from backend.gateway.routers.auth_router import router as auth_router
from backend.gateway.routers.users_router import router as users_router
from backend.gateway.routers.sources_router import router as sources_router
from backend.gateway.routers.events_router import router as events_router
from backend.gateway.routers.ingestion_router import router as ingestion_router
from backend.gateway.routers.pipelines_router import router as pipelines_router
from backend.gateway.routers.profiles_router import router as profiles_router
from backend.gateway.routers.identities_router import router as identities_router
from backend.gateway.routers.segments_router import router as segments_router
from backend.gateway.routers.audiences_router import router as audiences_router
from backend.gateway.routers.activation_router import router as activation_router
from backend.gateway.routers.quality_router import router as quality_router
from backend.gateway.routers.catalog_router import router as catalog_router
from backend.gateway.routers.lineage_router import router as lineage_router
from backend.gateway.routers.governance_router import router as governance_router
from backend.gateway.routers.consent_router import router as consent_router
from backend.gateway.routers.analytics_router import router as analytics_router
from backend.gateway.routers.ml_router import router as ml_router
from backend.gateway.routers.notifications_router import router as notifications_router

__all__ = [
    "auth_router",
    "users_router",
    "sources_router",
    "events_router",
    "ingestion_router",
    "pipelines_router",
    "profiles_router",
    "identities_router",
    "segments_router",
    "audiences_router",
    "activation_router",
    "quality_router",
    "catalog_router",
    "lineage_router",
    "governance_router",
    "consent_router",
    "analytics_router",
    "ml_router",
    "notifications_router",
]
