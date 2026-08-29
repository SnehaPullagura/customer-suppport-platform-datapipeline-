"""
Core Enterprise CDP Constants and Defaults.
"""

# Default system limits and timeouts
DEFAULT_PAGE_SIZE = 50
MAX_PAGE_SIZE = 1000
DEFAULT_TIMEOUT_SECONDS = 30
MAX_RETRY_ATTEMPTS = 5
DEFAULT_RETRY_BACKOFF_FACTOR = 2.0

# Ingestion limits
DEFAULT_BATCH_CHUNK_SIZE = 1000
MAX_BATCH_CHUNK_SIZE = 100000
DEFAULT_STREAM_BUFFER_MAX_SIZE = 10000
DEFAULT_STREAM_FLUSH_INTERVAL = 5.0  # seconds
MAX_DEAD_LETTER_RETENTION_DAYS = 30

# Identity Resolution Thresholds
DEFAULT_PROBABILISTIC_THRESHOLD = 0.85
DEFAULT_JARO_WINKLER_THRESHOLD = 0.88
DEFAULT_LEVENSHTEIN_THRESHOLD = 0.80
DEFAULT_SOUNDEX_WEIGHT = 0.70
HIGH_CONFIDENCE_THRESHOLD = 0.95
MEDIUM_CONFIDENCE_THRESHOLD = 0.75

# Data Quality Standard Weights
QUALITY_WEIGHT_COMPLETENESS = 0.25
QUALITY_WEIGHT_ACCURACY = 0.20
QUALITY_WEIGHT_VALIDITY = 0.20
QUALITY_WEIGHT_CONSISTENCY = 0.15
QUALITY_WEIGHT_UNIQUENESS = 0.10
QUALITY_WEIGHT_FRESHNESS = 0.10

# Data Classification Defaults
DEFAULT_RETENTION_DAYS_RESTRICTED = 365
DEFAULT_RETENTION_DAYS_CONFIDENTIAL = 730
DEFAULT_RETENTION_DAYS_INTERNAL = 1095
DEFAULT_RETENTION_DAYS_PUBLIC = 1825

# Standard PII Fields requiring governance masking
STANDARD_PII_FIELDS = {
    "email",
    "phone",
    "phone_number",
    "ssn",
    "national_id",
    "passport_number",
    "credit_card",
    "card_number",
    "cvv",
    "password",
    "date_of_birth",
    "ip_address",
    "street_address",
    "first_name",
    "last_name",
}

# API Rate Limits (requests per minute)
RATE_LIMIT_ANONYMOUS = 60
RATE_LIMIT_AUTHENTICATED = 600
RATE_LIMIT_SERVICE_ACCOUNT = 6000
RATE_LIMIT_STREAMING_INGEST = 30000

# Event Bus Topics
TOPIC_EVENTS_INGESTED = "cdp.events.ingested"
TOPIC_EVENTS_VALIDATED = "cdp.events.validated"
TOPIC_EVENTS_TRANSFORMED = "cdp.events.transformed"
TOPIC_PROFILES_UPDATED = "cdp.profiles.updated"
TOPIC_IDENTITIES_MERGED = "cdp.identities.merged"
TOPIC_SEGMENTS_RECALCULATED = "cdp.segments.recalculated"
TOPIC_ACTIVATION_TRIGGERED = "cdp.activation.triggered"
TOPIC_PIPELINE_STATUS = "cdp.pipeline.status"
TOPIC_DEAD_LETTER = "cdp.dead_letter"
