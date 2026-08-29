"""
Pytest Fixtures and Asynchronous Test Client Configuration.
Provides SQLite in-memory test database, async session fixtures, and test tokens.
"""

import asyncio
from typing import AsyncGenerator, Dict
import pytest
import pytest_asyncio
from httpx import ASGITransport, AsyncClient
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine

from backend.common.database import Base
from backend.common.security import create_access_token
from backend.common.types import UserRole
from backend.gateway.app import app
from backend.gateway.dependencies import get_db

TEST_DATABASE_URL = "sqlite+aiosqlite:///:memory:"

test_engine = create_async_engine(
    TEST_DATABASE_URL,
    connect_args={"check_same_thread": False},
    future=True,
)

TestingSessionLocal = async_sessionmaker(
    bind=test_engine,
    class_=AsyncSession,
    expire_on_commit=False,
    autocommit=False,
    autoflush=False,
)


@pytest_asyncio.fixture(scope="session")
def event_loop():
    """Create session-wide event loop for async tests."""
    loop = asyncio.get_event_loop_policy().new_event_loop()
    yield loop
    loop.close()


@pytest_asyncio.fixture(scope="function")
async def db_session() -> AsyncGenerator[AsyncSession, None]:
    """Provide a fresh SQLite in-memory database session per test function."""
    async with test_engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    async with TestingSessionLocal() as session:
        yield session
        await session.rollback()

    async with test_engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)


@pytest_asyncio.fixture(scope="function")
async def async_client(db_session: AsyncSession) -> AsyncGenerator[AsyncClient, None]:
    """Provide an HTTP test client connected to the FastAPI application with mocked database."""
    async def override_get_db():
        yield db_session

    app.dependency_overrides[get_db] = override_get_db

    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://testserver") as client:
        yield client

    app.dependency_overrides.clear()


@pytest.fixture
def admin_auth_headers() -> Dict[str, str]:
    """Provide Bearer token headers for a Platform Admin."""
    token = create_access_token(
        subject="test-admin-id",
        role=UserRole.PLATFORM_ADMIN,
        extra_claims={"email": "admin@test.io", "name": "Test Admin"},
    )
    return {"Authorization": f"Bearer {token}"}


@pytest.fixture
def marketing_auth_headers() -> Dict[str, str]:
    """Provide Bearer token headers for a Marketing User."""
    token = create_access_token(
        subject="test-marketing-id",
        role=UserRole.MARKETING_USER,
        extra_claims={"email": "marketing@test.io", "name": "Test Marketing"},
    )
    return {"Authorization": f"Bearer {token}"}
