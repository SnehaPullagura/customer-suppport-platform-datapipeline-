"""
Structured JSON and Console Logger for CDP Enterprise Platform.
Supports request context, correlation IDs, PII redaction, and log level filtering.
"""

import json
import logging
import sys
from datetime import datetime, timezone
from typing import Any, Dict, Optional
from backend.common.config import settings
from backend.common.constants import STANDARD_PII_FIELDS


class JSONFormatter(logging.Formatter):
    """Custom JSON formatter with ISO timestamps, log severity, and PII masking."""

    def format(self, record: logging.LogRecord) -> str:
        log_payload: Dict[str, Any] = {
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "level": record.levelname,
            "logger": record.name,
            "message": record.getMessage(),
            "module": record.module,
            "line": record.lineno,
            "process": record.process,
            "thread": record.threadName,
        }

        # Include custom fields passed in extra
        if hasattr(record, "extra_fields") and isinstance(record.extra_fields, dict):
            for k, v in record.extra_fields.items():
                if settings.ANONYMIZE_PII_LOGS and k.lower() in STANDARD_PII_FIELDS:
                    log_payload[k] = self._mask_pii(v)
                else:
                    log_payload[k] = v

        if hasattr(record, "correlation_id"):
            log_payload["correlation_id"] = record.correlation_id

        if record.exc_info:
            log_payload["exception"] = self.formatException(record.exc_info)

        return json.dumps(log_payload, default=str)

    @staticmethod
    def _mask_pii(value: Any) -> str:
        """Mask sensitive strings like emails and phone numbers."""
        if not value:
            return ""
        s = str(value)
        if "@" in s:
            parts = s.split("@")
            if len(parts) == 2:
                name, domain = parts
                masked_name = name[0] + "***" if len(name) > 1 else "*"
                return f"{masked_name}@{domain}"
        if len(s) > 4:
            return s[:2] + "*" * (len(s) - 4) + s[-2:]
        return "****"


def get_logger(name: str = "cdp") -> logging.Logger:
    """Retrieve or configure a structured logger instance."""
    logger = logging.getLogger(name)
    if not logger.handlers:
        logger.setLevel(getattr(logging, settings.LOG_LEVEL.upper(), logging.INFO))
        handler = logging.StreamHandler(sys.stdout)
        if settings.LOG_FORMAT.lower() == "json":
            handler.setFormatter(JSONFormatter())
        else:
            handler.setFormatter(
                logging.Formatter(
                    "[%(asctime)s] [%(levelname)s] [%(name)s:%(lineno)d] %(message)s"
                )
            )
        logger.addHandler(handler)
        logger.propagate = False
    return logger


# Default logger instance
logger = get_logger("cdp.platform")
