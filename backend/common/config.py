"""
CDP Enterprise Configuration Management using Pydantic Settings.
Loads configuration from environment variables with strong typing and sensible defaults.
"""

import os
from typing import List, Optional
from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Global Application Settings."""

    # Application Information
    APP_NAME: str = "Enterprise Customer Data Platform"
    APP_ENV: str = "development"
    APP_DEBUG: bool = True
    APP_HOST: str = "0.0.0.0"
    APP_PORT: int = 8000
    APP_SECRET_KEY: str = "cdp-secret-key-change-in-production-32-chars-minimum-length"
    API_V1_STR: str = "/api/v1"

    # Security & Tokens
    JWT_ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60
    REFRESH_TOKEN_EXPIRE_DAYS: int = 7
    MFA_ENABLED: bool = False
    CORS_ORIGINS: List[str] = [
        "http://localhost:3000",
        "http://localhost:5173",
        "http://127.0.0.1:3000",
        "http://127.0.0.1:5173",
    ]

    # Database (PostgreSQL / SQLite for local/test fallback)
    POSTGRES_SERVER: str = "localhost"
    POSTGRES_PORT: int = 5432
    POSTGRES_USER: str = "cdp_admin"
    POSTGRES_PASSWORD: str = "cdp_secure_password_dev"
    POSTGRES_DB: str = "cdp_enterprise"
    DATABASE_URL: Optional[str] = None

    # Cache & Message Broker (Redis)
    REDIS_HOST: str = "localhost"
    REDIS_PORT: int = 6379
    REDIS_PASSWORD: Optional[str] = None
    REDIS_DB: int = 0
    REDIS_URL: Optional[str] = None

    # Event Streaming (Kafka)
    KAFKA_BOOTSTRAP_SERVERS: str = "localhost:9092"
    KAFKA_CLIENT_ID: str = "cdp-event-producer"
    KAFKA_CONSUMER_GROUP: str = "cdp-stream-processors"
    KAFKA_EVENTS_TOPIC: str = "cdp.customer.events"
    KAFKA_DEAD_LETTER_TOPIC: str = "cdp.customer.events.dlq"

    # Storage & Object Store
    STORAGE_TYPE: str = "local"
    STORAGE_LOCAL_PATH: str = "./data/storage"
    S3_ENDPOINT_URL: Optional[str] = None
    S3_ACCESS_KEY_ID: Optional[str] = None
    S3_SECRET_ACCESS_KEY: Optional[str] = None
    S3_BUCKET_NAME: str = "cdp-data-lake"
    S3_REGION: str = "us-east-1"

    # Identity Resolution & Matching Defaults
    IDENTITY_DETERMINISTIC_MATCH_ENABLED: bool = True
    IDENTITY_PROBABILISTIC_MATCH_ENABLED: bool = True
    IDENTITY_PROBABILISTIC_THRESHOLD: float = 0.85
    IDENTITY_JARO_WINKLER_THRESHOLD: float = 0.88
    IDENTITY_LEVENSHTEIN_THRESHOLD: float = 0.80

    # Ingestion & Pipelines
    BATCH_INGESTION_MAX_WORKERS: int = 8
    BATCH_INGESTION_CHUNK_SIZE: int = 1000
    STREAM_BUFFER_SIZE: int = 5000
    STREAM_FLUSH_INTERVAL_SECONDS: float = 5.0

    # ML & Feature Store
    ML_MODEL_REGISTRY_PATH: str = "./ml/models/registry"
    FEATURE_STORE_PATH: str = "./ml/features/store"
    CHURN_PREDICTION_THRESHOLD: float = 0.65

    # Data Governance & Privacy
    DATA_RETENTION_DAYS_DEFAULT: int = 730
    ANONYMIZE_PII_LOGS: bool = True
    CONSENT_ENFORCEMENT_STRICT: bool = True
    RIGHT_TO_BE_FORGOTTEN_AUTO_DELETE: bool = False

    # Monitoring & Logging
    PROMETHEUS_METRICS_ENABLED: bool = True
    LOG_LEVEL: str = "INFO"
    LOG_FORMAT: str = "json"

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=True,
        extra="allow",
    )

    def get_database_url(self) -> str:
        """Construct database connection URL if not explicitly provided."""
        if self.DATABASE_URL:
            return self.DATABASE_URL
        return (
            f"postgresql+asyncpg://{self.POSTGRES_USER}:{self.POSTGRES_PASSWORD}"
            f"@{self.POSTGRES_SERVER}:{self.POSTGRES_PORT}/{self.POSTGRES_DB}"
        )

    def get_redis_url(self) -> str:
        """Construct redis connection URL if not explicitly provided."""
        if self.REDIS_URL:
            return self.REDIS_URL
        auth_part = f":{self.REDIS_PASSWORD}@" if self.REDIS_PASSWORD else ""
        return f"redis://{auth_part}{self.REDIS_HOST}:{self.REDIS_PORT}/{self.REDIS_DB}"


# Global settings singleton instance
settings = Settings()
