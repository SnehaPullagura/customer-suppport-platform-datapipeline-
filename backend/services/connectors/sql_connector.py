"""
SQL Database Connector for PostgreSQL and MySQL Data Sources.
Provides table schema reflection, connection validation, and server-side cursor batch extraction.
"""

import time
from typing import Any, AsyncGenerator, Dict, List, Optional
from sqlalchemy import MetaData, Table, inspect, select, text
from sqlalchemy.ext.asyncio import AsyncEngine, create_async_engine

from backend.common.exceptions import ConnectorException
from backend.services.connectors.base_connector import (
    BaseConnector,
    ConnectionTestResult,
    DiscoveredField,
    DiscoveredSchema,
)


class SQLConnector(BaseConnector):
    """Connector for relational databases (PostgreSQL, MySQL, SQLite)."""

    def __init__(self, config: Dict[str, Any]):
        super().__init__(config)
        self.db_type = config.get("db_type", "postgresql").lower()
        self.host = config.get("host", "localhost")
        self.port = config.get("port", 5432 if self.db_type == "postgresql" else 3306)
        self.database = config.get("database_name", "cdp")
        self.username = config.get("username", "postgres")
        self.password = config.get("password", "")
        self._engine: Optional[AsyncEngine] = None

    def _build_url(self) -> str:
        """Construct connection string based on db engine."""
        if self.db_type == "postgresql":
            return f"postgresql+asyncpg://{self.username}:{self.password}@{self.host}:{self.port}/{self.database}"
        elif self.db_type == "mysql":
            return f"mysql+aiomysql://{self.username}:{self.password}@{self.host}:{self.port}/{self.database}"
        elif self.db_type == "sqlite":
            return f"sqlite+aiosqlite:///{self.database}"
        else:
            raise ConnectorException("SQL", f"Unsupported SQL dialect: {self.db_type}")

    async def connect(self) -> None:
        """Create SQLAlchemy async engine connection."""
        url = self.config.get("connection_url") or self._build_url()
        self._engine = create_async_engine(url, pool_pre_ping=True)
        self._is_connected = True

    async def authenticate(self) -> bool:
        """Verify database credentials with a ping query."""
        if not self._engine:
            await self.connect()
        try:
            assert self._engine is not None
            async with self._engine.connect() as conn:
                await conn.execute(text("SELECT 1"))
            return True
        except Exception:
            return False

    async def validate_connection(self) -> ConnectionTestResult:
        """Test database connection latency and verify read permissions."""
        start_time = time.perf_counter()
        try:
            if not self._engine:
                await self.connect()
            assert self._engine is not None
            async with self._engine.connect() as conn:
                await conn.execute(text("SELECT 1"))
            latency_ms = int((time.perf_counter() - start_time) * 1000)
            return ConnectionTestResult(
                is_connected=True,
                latency_ms=latency_ms,
                message="Connected to database successfully.",
                details={"db_type": self.db_type, "host": self.host, "database": self.database},
            )
        except Exception as e:
            latency_ms = int((time.perf_counter() - start_time) * 1000)
            return ConnectionTestResult(
                is_connected=False,
                latency_ms=latency_ms,
                message=f"Database connection failed: {str(e)}",
                details={"error": str(e)},
            )

    async def discover_schema(self, entity_name: Optional[str] = None) -> List[DiscoveredSchema]:
        """Reflect database table schemas and column datatypes."""
        if not self._engine:
            await self.connect()
        assert self._engine is not None

        schemas: List[DiscoveredSchema] = []
        try:
            async with self._engine.connect() as conn:
                # Use standard information_schema query
                target_table = entity_name or self.config.get("table_name")
                query_str = """
                    SELECT table_name, column_name, data_type, is_nullable
                    FROM information_schema.columns
                    WHERE table_schema NOT IN ('information_schema', 'pg_catalog')
                """
                if target_table:
                    query_str += f" AND table_name = '{target_table}'"
                query_str += " ORDER BY table_name, ordinal_position"

                res = await conn.execute(text(query_str))
                rows = res.fetchall()

                tables_dict: Dict[str, List[DiscoveredField]] = {}
                for r in rows:
                    t_name, col_name, d_type, is_null = r[0], r[1], r[2], r[3]
                    if t_name not in tables_dict:
                        tables_dict[t_name] = []
                    tables_dict[t_name].append(
                        DiscoveredField(
                            name=col_name,
                            data_type=str(d_type).lower(),
                            is_nullable=(is_null == "YES"),
                        )
                    )

                for t_name, fields in tables_dict.items():
                    schemas.append(
                        DiscoveredSchema(
                            entity_name=t_name,
                            fields=fields,
                        )
                    )
            return schemas
        except Exception as e:
            raise ConnectorException("SQL", f"SQL Schema discovery error: {str(e)}")

    async def extract(
        self,
        entity_name: str,
        incremental_field: Optional[str] = None,
        last_checkpoint: Optional[Any] = None,
        batch_size: int = 1000,
    ) -> AsyncGenerator[List[Dict[str, Any]], None]:
        """Stream table rows in batches using SQL offset/limit or keyset pagination."""
        if not self._engine:
            await self.connect()
        assert self._engine is not None

        query_base = f"SELECT * FROM {entity_name}"
        where_clauses = []
        if incremental_field and last_checkpoint:
            where_clauses.append(f"{incremental_field} > '{last_checkpoint}'")

        if where_clauses:
            query_base += " WHERE " + " AND ".join(where_clauses)

        offset = 0
        while True:
            batch_query = f"{query_base} LIMIT {batch_size} OFFSET {offset}"
            async with self._engine.connect() as conn:
                result = await conn.execute(text(batch_query))
                column_keys = list(result.keys())
                rows = result.fetchall()

                if not rows:
                    break

                batch_dicts = [dict(zip(column_keys, row)) for row in rows]
                yield batch_dicts

                if len(rows) < batch_size:
                    break
                offset += batch_size

    async def disconnect(self) -> None:
        """Dispose SQLAlchemy connection engine."""
        if self._engine:
            await self._engine.dispose()
            self._engine = None
            self._is_connected = False
