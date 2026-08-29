"""
Enterprise Customer Data Platform (CDP) - FastAPI Gateway Application Entrypoint.
Initializes microservices middleware, database connections, asynchronous event bus,
Prometheus metrics, and all 17 domain router endpoints under /api/v1.
"""

from contextlib import asynccontextmanager
from typing import AsyncGenerator
from fastapi import FastAPI, Response, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import PlainTextResponse

from backend.common.config import settings
from backend.common.database import close_db, init_db
from backend.common.event_bus import event_bus
from backend.common.logging import logger
from backend.common.telemetry import telemetry
from backend.gateway.middleware import RequestTracingMiddleware
from backend.gateway.routers import (
    activation_router,
    analytics_router,
    audiences_router,
    auth_router,
    catalog_router,
    consent_router,
    events_router,
    governance_router,
    identities_router,
    ingestion_router,
    lineage_router,
    ml_router,
    notifications_router,
    pipelines_router,
    profiles_router,
    quality_router,
    segments_router,
    sources_router,
    users_router,
)
from backend.services.ingestion.streaming_ingestion_service import streaming_engine


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncGenerator[None, None]:
    """Application lifespan lifecycle manager: Boot up background services and teardown on shutdown."""
    logger.info(f"Starting {settings.APP_NAME} in [{settings.APP_ENV}] mode...")

    # 1. Initialize Database Tables and Auto-Seed Demo Users
    try:
        await init_db()
        from data.seeds.seed_data import seed_database
        from backend.common.database import get_standalone_session
        from sqlalchemy import select, func
        from backend.models.auth import User
        async with get_standalone_session() as session:
            res = await session.execute(select(func.count(User.id)))
            user_count = res.scalar() or 0
            if user_count == 0:
                logger.info("Empty database detected. Running automatic enterprise database seeder...")
                await seed_database()
    except Exception as e:
        logger.error("Database initialization failed", extra={"error": str(e)})

    # 2. Start Asynchronous Event Bus Worker
    await event_bus.start()

    # 3. Start Streaming Ingestion Buffer Worker
    await streaming_engine.start()

    logger.info("All background engines and event dispatchers initialized.")
    yield

    # Teardown
    logger.info("Shutting down background engines...")
    await streaming_engine.stop()
    await event_bus.stop()
    await close_db()
    logger.info("Application shutdown complete.")


# Initialize FastAPI Application
app = FastAPI(
    title=settings.APP_NAME,
    description="Enterprise Customer Data Collection, Unification, Identity Resolution, Analytics, and Activation Platform",
    version="1.0.0",
    lifespan=lifespan,
    docs_url="/docs",
    redoc_url="/redoc",
    openapi_url="/openapi.json",
)

# 1. Mount Custom Tracing Middleware
app.add_middleware(RequestTracingMiddleware)

# 2. Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS or ["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Health & Liveness Probes
@app.get("/health", tags=["System Health"], status_code=status.HTTP_200_OK)
async def health_check():
    """Liveness probe for Kubernetes and load balancers."""
    return {
        "status": "healthy",
        "app_name": settings.APP_NAME,
        "environment": settings.APP_ENV,
        "event_bus": event_bus.get_stats(),
    }


# Prometheus Metrics Scrape Endpoint
@app.get("/metrics", tags=["Telemetry"], response_class=PlainTextResponse)
async def get_metrics():
    """Prometheus exposition format metrics export."""
    return Response(content=telemetry.get_metrics_payload(), media_type="text/plain")


# Mount All 17 Domain Routers under /api/v1
v1_str = settings.API_V1_STR
app.include_router(auth_router, prefix=v1_str)
app.include_router(users_router, prefix=v1_str)
app.include_router(sources_router, prefix=v1_str)
app.include_router(events_router, prefix=v1_str)
app.include_router(ingestion_router, prefix=v1_str)
app.include_router(pipelines_router, prefix=v1_str)
app.include_router(profiles_router, prefix=v1_str)
app.include_router(identities_router, prefix=v1_str)
app.include_router(segments_router, prefix=v1_str)
app.include_router(audiences_router, prefix=v1_str)
app.include_router(activation_router, prefix=v1_str)
app.include_router(quality_router, prefix=v1_str)
app.include_router(catalog_router, prefix=v1_str)
app.include_router(lineage_router, prefix=v1_str)
app.include_router(governance_router, prefix=v1_str)
app.include_router(consent_router, prefix=v1_str)
app.include_router(analytics_router, prefix=v1_str)
app.include_router(ml_router, prefix=v1_str)
app.include_router(notifications_router, prefix=v1_str)
