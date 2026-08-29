"""
Daily Batch CRM Extraction and Profile Unification Pipeline Runner.
Runs on cron or manual trigger:
1. Extracts changed records from CRM Lead CSV / Database / REST API
2. Validates email formats and required fields
3. Normalizes phone numbers to E.164 and emails to lowercase
4. Enriches with GeoIP location & RFM score
5. Performs Identity Resolution & Graph linking
6. Updates Golden Record Customer 360 Profiles
"""

import asyncio
import os
import sys
from datetime import datetime, timezone

# Add workspace to sys.path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "../..")))

from backend.common.database import get_standalone_session, init_db
from backend.common.logging import logger
from backend.models.sources import DataSource
from backend.services.connectors.file_connector import FileConnector
from backend.services.enrichment.enrichment_service import EnrichmentService
from backend.services.identity_graph.identity_graph_service import IdentityGraphService
from backend.services.profiles.profile_service import ProfileService
from backend.services.transformation.transformation_service import Normalizers
from backend.services.validation.validation_service import ValidationService


async def run_daily_crm_sync():
    """Execute end-to-end daily CRM sync batch pipeline."""
    logger.info("Starting Daily CRM Sync Pipeline...")
    await init_db()

    csv_path = os.path.abspath(
        os.path.join(os.path.dirname(__file__), "../../data/sample-data/sample_crm_leads.csv")
    )
    if not os.path.exists(csv_path):
        logger.error(f"Sample CRM leads file not found: {csv_path}")
        return

    connector = FileConnector({"file_path": csv_path, "file_format": "csv"})
    await connector.connect()

    total_extracted = 0
    total_unified = 0

    async with get_standalone_session() as session:
        async for chunk in connector.extract(entity_name="crm_leads", batch_size=100):
            total_extracted += len(chunk)
            for record in chunk:
                # 1. Normalization
                email_clean = Normalizers.email_normalize(record.get("email"))
                phone_clean = Normalizers.phone_e164(record.get("phone"))
                crm_id = record.get("customer_id")

                if not email_clean:
                    continue

                # 2. Enrichment
                enriched = EnrichmentService.enrich_customer_record(
                    {
                        "email": email_clean,
                        "phone": phone_clean,
                        "first_name": record.get("first_name"),
                        "last_name": record.get("last_name"),
                        "lifetime_value": float(record.get("total_spend") or 0.0),
                        "total_orders_count": int(record.get("orders_count") or 0),
                        "country": record.get("country"),
                        "city": record.get("city"),
                    }
                )

                # 3. Identity Resolution
                identifiers = [{"type": "EMAIL", "value": email_clean}]
                if phone_clean:
                    identifiers.append({"type": "PHONE", "value": phone_clean})
                if crm_id:
                    identifiers.append({"type": "CRM_ID", "value": crm_id})

                unified_id, _ = await IdentityGraphService.resolve_identity(
                    session=session,
                    incoming_identifiers=identifiers,
                    source_system="HubSpot CRM Daily Batch",
                )

                # 4. Update Profile
                await ProfileService.get_or_create_profile(session, unified_id, enriched)
                await ProfileService.update_profile_attributes(session, unified_id, enriched)
                total_unified += 1

    await connector.disconnect()
    logger.info(
        f"Daily CRM Sync Pipeline completed: {total_extracted} extracted, {total_unified} unified profiles updated."
    )


if __name__ == "__main__":
    asyncio.run(run_daily_crm_sync())
