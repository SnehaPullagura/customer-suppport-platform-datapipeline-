"""
Enterprise CDP Database Seeder.
Populates realistic demo data: Platform Admin, Data Sources, Standard Event Schemas,
Sample Customer Profiles, Identity Graph Nodes & Edges, Segments, and Pipelines.
"""

import asyncio
import os
import sys
from datetime import datetime, timedelta, timezone

# Ensure project root is in sys.path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "../..")))

from sqlalchemy.ext.asyncio import AsyncSession

from backend.common.config import settings
from backend.common.database import get_standalone_session, init_db
from backend.common.logging import logger
from backend.common.security import get_password_hash
from backend.common.types import (
    DataClassification,
    EventType,
    QualityDimension,
    SegmentType,
    SourceHealthStatus,
    SourceType,
    SyncFrequency,
    UserRole,
)
from backend.models.auth import Permission, Role, User
from backend.models.catalog import CatalogAsset, CatalogField, DataDictionaryEntry
from backend.models.events import EventSchemaDefinition
from backend.models.governance import DataPolicy, MaskingRule, RetentionPolicy
from backend.models.identities import IdentityEdge, IdentityNode, MatchingRule
from backend.models.pipelines import Pipeline, PipelineStep
from backend.models.profiles import (
    CustomerAttribute,
    CustomerDevice,
    CustomerIdentifier,
    CustomerLocation,
    CustomerPreference,
    CustomerProfile,
)
from backend.models.quality import DatasetQualityScore, DimensionScore, QualityRule
from backend.models.segmentation import Segment, SegmentMembership, SegmentRule
from backend.models.sources import ConnectorConfig, DataSource, SourceField, SourceSchema, SyncSchedule
from backend.services.events.event_service import STANDARD_EVENT_SCHEMAS


async def seed_database() -> None:
    """Run all seed initializations inside a transactional async session."""
    logger.info("Initializing database schemas...")
    await init_db()

    async with get_standalone_session() as session:
        now = datetime.now(timezone.utc)

        # ---------------------------------------------------------------------
        # 1. ROLES & PERMISSIONS
        # ---------------------------------------------------------------------
        logger.info("Seeding roles and permissions...")
        admin_role = Role(
            name=UserRole.PLATFORM_ADMIN.value,
            description="Full administrative access across all platform modules",
            is_system_role=True,
        )
        engineer_role = Role(
            name=UserRole.DATA_ENGINEER.value,
            description="Manage sources, pipelines, connectors, schemas, and identity resolution",
            is_system_role=True,
        )
        analyst_role = Role(
            name=UserRole.DATA_ANALYST.value,
            description="Explore Customer 360, build segments, query data catalog and analytics",
            is_system_role=True,
        )
        marketing_role = Role(
            name=UserRole.MARKETING_USER.value,
            description="Build segments, manage audiences, and trigger downstream activations",
            is_system_role=True,
        )
        session.add_all([admin_role, engineer_role, analyst_role, marketing_role])
        await session.flush()

        # ---------------------------------------------------------------------
        # 2. DEFAULT ADMIN & DEMO USERS
        # ---------------------------------------------------------------------
        logger.info("Seeding default users...")
        admin_user = User(
            email="admin@enterprise-cdp.io",
            hashed_password=get_password_hash("Admin123!Safe"),
            full_name="Platform Administrator",
            primary_role=UserRole.PLATFORM_ADMIN.value,
            is_superuser=True,
            is_active=True,
        )
        admin_user.roles.append(admin_role)

        engineer_user = User(
            email="engineer@enterprise-cdp.io",
            hashed_password=get_password_hash("Engineer123!Safe"),
            full_name="Lead Data Engineer",
            primary_role=UserRole.DATA_ENGINEER.value,
            is_superuser=False,
            is_active=True,
        )
        engineer_user.roles.append(engineer_role)

        marketing_user = User(
            email="marketing@enterprise-cdp.io",
            hashed_password=get_password_hash("Marketing123!Safe"),
            full_name="Growth Marketing Manager",
            primary_role=UserRole.MARKETING_USER.value,
            is_superuser=False,
            is_active=True,
        )
        marketing_user.roles.append(marketing_role)

        session.add_all([admin_user, engineer_user, marketing_user])
        await session.flush()

        # ---------------------------------------------------------------------
        # 3. DATA SOURCES & CONNECTORS
        # ---------------------------------------------------------------------
        logger.info("Seeding data sources and connectors...")
        crm_source = DataSource(
            name="HubSpot CRM Sync",
            description="Daily contact and lifecycle stage synchronization",
            source_type=SourceType.REST_API.value,
            owner="crm-operations",
            is_enabled=True,
            health_status=SourceHealthStatus.HEALTHY.value,
            last_synced_at=now - timedelta(hours=2),
            last_health_check_at=now - timedelta(minutes=15),
            health_message="API response 200 OK (latency: 42ms)",
        )
        crm_source.connector_config = ConnectorConfig(
            connector_type=SourceType.REST_API.value,
            base_url="https://api.hubspot.com",
            endpoint_path="crm/v3/objects/contacts",
            auth_type="BEARER",
            retry_limit=3,
            timeout_seconds=30,
        )
        crm_source.sync_schedule = SyncSchedule(
            frequency=SyncFrequency.DAILY.value,
            cron_expression="0 2 * * *",
            is_active=True,
            next_run_at=now + timedelta(hours=22),
        )

        web_source = DataSource(
            name="E-Commerce Web SDK",
            description="Real-time web clickstream, cart additions, and checkout events",
            source_type=SourceType.SDK.value,
            owner="growth-engineering",
            is_enabled=True,
            health_status=SourceHealthStatus.HEALTHY.value,
            last_synced_at=now,
            last_health_check_at=now - timedelta(minutes=5),
            health_message="Streaming buffer active (0 lag)",
        )

        db_source = DataSource(
            name="PostgreSQL Commerce DB",
            description="Transactional orders, items, payments, and refunds table replica",
            source_type=SourceType.POSTGRESQL.value,
            owner="data-engineering",
            is_enabled=True,
            health_status=SourceHealthStatus.HEALTHY.value,
            last_synced_at=now - timedelta(hours=1),
            last_health_check_at=now - timedelta(minutes=10),
            health_message="Connected to replica port 5432 (latency: 4ms)",
        )
        db_source.connector_config = ConnectorConfig(
            connector_type=SourceType.POSTGRESQL.value,
            host="localhost",
            port=5432,
            database_name="commerce_replica",
            username="readonly_cdp",
            auth_type="PASSWORD",
        )

        session.add_all([crm_source, web_source, db_source])
        await session.flush()

        # ---------------------------------------------------------------------
        # 4. EVENT SCHEMA DEFINITIONS
        # ---------------------------------------------------------------------
        logger.info("Seeding canonical event schemas...")
        for evt_type, schema_dict in STANDARD_EVENT_SCHEMAS.items():
            schema_def = EventSchemaDefinition(
                event_type=evt_type,
                description=f"Standard schema contract for {evt_type} event",
                json_schema=schema_dict,
                version=1,
                is_strict=False,
                is_active=True,
            )
            session.add(schema_def)
        await session.flush()

        # ---------------------------------------------------------------------
        # 5. SAMPLE CUSTOMER PROFILES & IDENTITY GRAPH
        # ---------------------------------------------------------------------
        logger.info("Seeding customer profiles and identity graph...")
        sample_customers = [
            {
                "id": "cust_100001",
                "email": "sarah.connor@cyberdyne.io",
                "phone": "+14155550199",
                "first_name": "Sarah",
                "last_name": "Connor",
                "ltv": 12540.00,
                "orders": 18,
                "aov": 696.67,
                "engagement": 88.5,
                "churn": 0.08,
                "crm_id": "HS-99812",
                "device_id": "d_ios_8819aa",
            },
            {
                "id": "cust_100002",
                "email": "john.wick@continental.com",
                "phone": "+12125550144",
                "first_name": "John",
                "last_name": "Wick",
                "ltv": 45200.00,
                "orders": 34,
                "aov": 1329.41,
                "engagement": 94.0,
                "churn": 0.04,
                "crm_id": "HS-44120",
                "device_id": "d_mac_4411ee",
            },
            {
                "id": "cust_100003",
                "email": "ellen.ripley@weyland.corp",
                "phone": "+13125550188",
                "first_name": "Ellen",
                "last_name": "Ripley",
                "ltv": 890.00,
                "orders": 3,
                "aov": 296.67,
                "engagement": 45.0,
                "churn": 0.52,
                "crm_id": "HS-11029",
                "device_id": "d_win_9933cc",
            },
        ]

        for c in sample_customers:
            prof = CustomerProfile(
                unified_customer_id=c["id"],
                primary_email=c["email"],
                primary_phone=c["phone"],
                first_name=c["first_name"],
                last_name=c["last_name"],
                full_name=f"{c['first_name']} {c['last_name']}",
                lifetime_value=c["ltv"],
                total_orders_count=c["orders"],
                average_order_value=c["aov"],
                first_seen_at=now - timedelta(days=120),
                last_seen_at=now - timedelta(hours=4),
                last_purchase_at=now - timedelta(days=8),
                engagement_score=c["engagement"],
                churn_risk_score=c["churn"],
                status="ACTIVE",
                custom_attributes={"loyalty_tier": "VIP" if c["ltv"] > 10000 else "Standard", "segment": "High Value"},
            )
            prof.preferences = CustomerPreference(
                customer_profile_id=prof.id,
                preferred_language="en",
                preferred_currency="USD",
                email_subscription=True,
                sms_subscription=True,
                push_subscription=True,
                interest_categories=["Electronics", "Apparel"],
            )
            prof.locations.append(
                CustomerLocation(
                    customer_profile_id=prof.id,
                    country="United States",
                    region="California",
                    city="San Francisco",
                    is_primary=True,
                )
            )
            prof.devices.append(
                CustomerDevice(
                    customer_profile_id=prof.id,
                    device_id=c["device_id"],
                    device_type="mobile" if "ios" in c["device_id"] else "desktop",
                    last_active_at=now - timedelta(hours=4),
                )
            )
            session.add(prof)

            # Identity Nodes
            node_email = IdentityNode(
                unified_customer_id=c["id"],
                identifier_type="EMAIL",
                identifier_value=c["email"],
                normalized_value=c["email"].lower(),
                source_system="HubSpot CRM",
                first_seen_at=now - timedelta(days=120),
                last_seen_at=now - timedelta(hours=4),
            )
            node_phone = IdentityNode(
                unified_customer_id=c["id"],
                identifier_type="PHONE",
                identifier_value=c["phone"],
                normalized_value=c["phone"],
                source_system="HubSpot CRM",
                first_seen_at=now - timedelta(days=120),
                last_seen_at=now - timedelta(hours=4),
            )
            node_dev = IdentityNode(
                unified_customer_id=c["id"],
                identifier_type="DEVICE_ID",
                identifier_value=c["device_id"],
                normalized_value=c["device_id"],
                source_system="Web SDK",
                first_seen_at=now - timedelta(days=90),
                last_seen_at=now - timedelta(hours=4),
            )
            session.add_all([node_email, node_phone, node_dev])
            await session.flush()

            # Identity Edges connecting email <-> phone and email <-> device
            edge1 = IdentityEdge(
                source_node_id=node_email.id,
                target_node_id=node_phone.id,
                match_strategy="DETERMINISTIC_EXACT",
                confidence_score=1.0,
                evidence={"source": "HubSpot Contact Form"},
                is_active=True,
            )
            edge2 = IdentityEdge(
                source_node_id=node_email.id,
                target_node_id=node_dev.id,
                match_strategy="PROBABILISTIC",
                confidence_score=0.92,
                evidence={"source": "Authenticated Login Session"},
                is_active=True,
            )
            session.add_all([edge1, edge2])

        await session.flush()

        # ---------------------------------------------------------------------
        # 6. SAMPLE SEGMENTS
        # ---------------------------------------------------------------------
        logger.info("Seeding dynamic segments...")
        seg1 = Segment(
            name="High-Value VIP Customers",
            description="Customers with Total Spend > $10,000 and 5+ Orders",
            segment_type=SegmentType.DYNAMIC.value,
            rule_expression={
                "combinator": "AND",
                "rules": [
                    {"field": "lifetime_value", "operator": "GREATER_THAN", "value": 10000},
                    {"field": "total_orders_count", "operator": "GREATER_THAN_OR_EQUAL", "value": 5},
                ],
            },
            member_count=2,
            is_active=True,
            last_recalculated_at=now,
        )
        session.add(seg1)
        await session.flush()

        session.add_all([
            SegmentMembership(segment_id=seg1.id, unified_customer_id="cust_100001", is_active=True),
            SegmentMembership(segment_id=seg1.id, unified_customer_id="cust_100002", is_active=True),
        ])

        # ---------------------------------------------------------------------
        # 7. SAMPLE DATA QUALITY & GOVERNANCE POLICIES
        # ---------------------------------------------------------------------
        logger.info("Seeding data quality rules and governance policies...")
        score_snap = DatasetQualityScore(
            dataset_name="customer_profiles",
            evaluated_at=now,
            overall_score=96.5,
            total_records_evaluated=3,
            passed_rules_count=6,
            failed_rules_count=0,
            status="PASSED",
        )
        session.add(score_snap)
        await session.flush()

        dim_scores = [
            DimensionScore(dataset_score_id=score_snap.id, dimension="COMPLETENESS", score=98.0, evaluated_fields_count=8),
            DimensionScore(dataset_score_id=score_snap.id, dimension="ACCURACY", score=97.0, evaluated_fields_count=8),
            DimensionScore(dataset_score_id=score_snap.id, dimension="VALIDITY", score=99.0, evaluated_fields_count=8),
            DimensionScore(dataset_score_id=score_snap.id, dimension="CONSISTENCY", score=96.0, evaluated_fields_count=8),
            DimensionScore(dataset_score_id=score_snap.id, dimension="UNIQUENESS", score=100.0, evaluated_fields_count=8),
            DimensionScore(dataset_score_id=score_snap.id, dimension="FRESHNESS", score=95.0, evaluated_fields_count=8),
        ]
        session.add_all(dim_scores)

        # Governance Policy & Masking
        pol = DataPolicy(
            name="GDPR Compliance & Right to Erasure",
            policy_type="GDPR",
            classification_level=DataClassification.RESTRICTED.value,
            enforcement_action="BLOCK_AND_ALERT",
            policy_rules={"require_consent": True, "mask_pii_export": True},
            is_active=True,
        )
        mask1 = MaskingRule(
            field_name="email",
            masking_technique="PARTIAL_MASK",
            is_active=True,
        )
        mask2 = MaskingRule(
            field_name="phone",
            masking_technique="PARTIAL_MASK",
            is_active=True,
        )
        session.add_all([pol, mask1, mask2])

        # ---------------------------------------------------------------------
        # 8. DATA CATALOG & BUSINESS GLOSSARY
        # ---------------------------------------------------------------------
        logger.info("Seeding data catalog and glossary...")
        cat_asset = CatalogAsset(
            name="customer_profiles_gold",
            display_name="Customer 360 Golden Record",
            description="Unified, deduplicated customer master record with computed lifetime metrics",
            source_system="CDP Identity Engine",
            asset_type="TABLE",
            classification=DataClassification.CONFIDENTIAL.value,
            quality_score=96.5,
            record_count=3,
        )
        session.add(cat_asset)
        await session.flush()

        cat_fields = [
            CatalogField(asset_id=cat_asset.id, field_name="unified_customer_id", data_type="string", is_primary_key=True),
            CatalogField(asset_id=cat_asset.id, field_name="primary_email", data_type="string", is_pii=True),
            CatalogField(asset_id=cat_asset.id, field_name="lifetime_value", data_type="float", is_pii=False),
            CatalogField(asset_id=cat_asset.id, field_name="engagement_score", data_type="float", is_pii=False),
        ]
        session.add_all(cat_fields)

        glossary_items = [
            DataDictionaryEntry(
                term="Customer Lifetime Value (LTV)",
                business_definition="The cumulative gross monetary revenue generated by a customer across all historical orders minus processed refunds.",
                technical_calculation="SUM(orders.total_amount) - SUM(refunds.amount)",
                domain="COMMERCE",
            ),
            DataDictionaryEntry(
                term="RFM Score",
                business_definition="A 3-digit behavioral segmentation index evaluating Recency (1-5), Frequency (1-5), and Monetary spend (1-5).",
                technical_calculation="CONCAT(recency_quintile, frequency_quintile, monetary_quintile)",
                domain="CUSTOMER_360",
            ),
            DataDictionaryEntry(
                term="Churn Risk Probability",
                business_definition="The likelihood (0.0 to 1.0) that a customer will not make a purchase in the subsequent 90 days.",
                technical_calculation="Logistic Sigmoid Regression over days inactive, order frequency, and engagement score.",
                domain="PREDICTIVE_AI",
            ),
        ]
        session.add_all(glossary_items)

        # Commit all transactions
        await session.commit()
        logger.info("Enterprise database seed completed successfully.")


if __name__ == "__main__":
    asyncio.run(seed_database())
