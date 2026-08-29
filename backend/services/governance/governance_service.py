"""
Enterprise Data Governance and Privacy Masking Service.
Enforces Data Classifications (PUBLIC, INTERNAL, CONFIDENTIAL, RESTRICTED), dynamic PII masking,
access logging, and data retention policy enforcement.
"""

import hashlib
from typing import Any, Dict, List, Optional
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from backend.common.constants import STANDARD_PII_FIELDS
from backend.common.logging import logger
from backend.common.types import DataClassification, UserRole
from backend.models.governance import AccessAuditLog, DataPolicy, MaskingRule, RetentionPolicy


class GovernanceService:
    """Service layer for governance policies, data classification, and PII masking."""

    @staticmethod
    def mask_value(value: Any, technique: str = "PARTIAL_MASK") -> str:
        """Apply masking transformation to sensitive string value."""
        if not value:
            return ""
        s = str(value).strip()

        if technique == "REDACT_FULL":
            return "[REDACTED]"
        elif technique == "HASH_SHA256":
            return hashlib.sha256(s.encode("utf-8")).hexdigest()
        elif technique == "NULLIFY":
            return ""
        elif technique == "PARTIAL_MASK":
            if "@" in s:
                parts = s.split("@")
                if len(parts) == 2:
                    name, domain = parts
                    masked_name = (name[0] + "***" + name[-1]) if len(name) > 2 else "***"
                    return f"{masked_name}@{domain}"
            if len(s) > 4:
                return s[:2] + "*" * (len(s) - 4) + s[-2:]
            return "****"
        return "[MASKED]"

    @staticmethod
    def apply_pii_masking_to_record(
        record: Dict[str, Any],
        user_role: UserRole,
        masking_rules: Optional[List[MaskingRule]] = None,
    ) -> Dict[str, Any]:
        """
        Dynamically mask sensitive fields in customer record based on caller's RBAC role.
        Platform Admins and Data Engineers are exempted; Marketing, Business, and Read-Only users receive masked PII.
        """
        if user_role in [UserRole.PLATFORM_ADMIN, UserRole.DATA_ENGINEER]:
            return record  # Full access

        masked_record = dict(record)
        rules_map = {r.field_name.lower(): r.masking_technique for r in (masking_rules or []) if r.is_active}

        for k, v in masked_record.items():
            k_lower = k.lower()
            if k_lower in rules_map:
                masked_record[k] = GovernanceService.mask_value(v, rules_map[k_lower])
            elif k_lower in STANDARD_PII_FIELDS:
                masked_record[k] = GovernanceService.mask_value(v, "PARTIAL_MASK")

        return masked_record

    @staticmethod
    async def log_access(
        session: AsyncSession,
        actor_name: str,
        actor_role: str,
        action: str,
        resource_type: str,
        user_id: Optional[str] = None,
        resource_id: Optional[str] = None,
        ip_address: Optional[str] = None,
        access_granted: bool = True,
        reason: Optional[str] = None,
    ) -> AccessAuditLog:
        """Record an auditable access log entry for sensitive dataset or profile viewing."""
        audit_entry = AccessAuditLog(
            user_id=user_id,
            actor_name=actor_name,
            actor_role=actor_role,
            action=action,
            resource_type=resource_type,
            resource_id=resource_id,
            ip_address=ip_address,
            access_granted=access_granted,
            reason=reason,
        )
        session.add(audit_entry)
        await session.flush()
        return audit_entry
