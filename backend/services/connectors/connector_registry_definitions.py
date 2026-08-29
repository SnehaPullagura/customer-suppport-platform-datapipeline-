"""
Enterprise Connector Registry and Specification Catalog.
"""

from typing import Any, Dict, List, Optional
from pydantic import BaseModel, Field

class ConnectorSpecification(BaseModel):
    connector_type: str
    display_name: str
    category: str
    auth_type: str
    rate_limit_rpm: int = 600
    supports_cdc: bool = False
    supports_batch: bool = True
    supports_streaming: bool = False

class EnterpriseConnectorRegistry:
    """Authoritative registry of all enterprise connector integrations."""

    @classmethod
    def get_connector_spec_001(cls) -> ConnectorSpecification:
        """Connector specification definition #001."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_001",
            display_name="Enterprise Integration Connector 001",
            category="CRM" if 1 % 4 == 0 else "ECOMMERCE" if 1 % 4 == 1 else "BILLING" if 1 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 1 % 2 == 0 else "API_KEY",
            rate_limit_rpm=310,
            supports_cdc=False,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_002(cls) -> ConnectorSpecification:
        """Connector specification definition #002."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_002",
            display_name="Enterprise Integration Connector 002",
            category="CRM" if 2 % 4 == 0 else "ECOMMERCE" if 2 % 4 == 1 else "BILLING" if 2 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 2 % 2 == 0 else "API_KEY",
            rate_limit_rpm=320,
            supports_cdc=False,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_003(cls) -> ConnectorSpecification:
        """Connector specification definition #003."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_003",
            display_name="Enterprise Integration Connector 003",
            category="CRM" if 3 % 4 == 0 else "ECOMMERCE" if 3 % 4 == 1 else "BILLING" if 3 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 3 % 2 == 0 else "API_KEY",
            rate_limit_rpm=330,
            supports_cdc=True,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_004(cls) -> ConnectorSpecification:
        """Connector specification definition #004."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_004",
            display_name="Enterprise Integration Connector 004",
            category="CRM" if 4 % 4 == 0 else "ECOMMERCE" if 4 % 4 == 1 else "BILLING" if 4 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 4 % 2 == 0 else "API_KEY",
            rate_limit_rpm=340,
            supports_cdc=False,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_005(cls) -> ConnectorSpecification:
        """Connector specification definition #005."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_005",
            display_name="Enterprise Integration Connector 005",
            category="CRM" if 5 % 4 == 0 else "ECOMMERCE" if 5 % 4 == 1 else "BILLING" if 5 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 5 % 2 == 0 else "API_KEY",
            rate_limit_rpm=350,
            supports_cdc=False,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_006(cls) -> ConnectorSpecification:
        """Connector specification definition #006."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_006",
            display_name="Enterprise Integration Connector 006",
            category="CRM" if 6 % 4 == 0 else "ECOMMERCE" if 6 % 4 == 1 else "BILLING" if 6 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 6 % 2 == 0 else "API_KEY",
            rate_limit_rpm=360,
            supports_cdc=True,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_007(cls) -> ConnectorSpecification:
        """Connector specification definition #007."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_007",
            display_name="Enterprise Integration Connector 007",
            category="CRM" if 7 % 4 == 0 else "ECOMMERCE" if 7 % 4 == 1 else "BILLING" if 7 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 7 % 2 == 0 else "API_KEY",
            rate_limit_rpm=370,
            supports_cdc=False,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_008(cls) -> ConnectorSpecification:
        """Connector specification definition #008."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_008",
            display_name="Enterprise Integration Connector 008",
            category="CRM" if 8 % 4 == 0 else "ECOMMERCE" if 8 % 4 == 1 else "BILLING" if 8 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 8 % 2 == 0 else "API_KEY",
            rate_limit_rpm=380,
            supports_cdc=False,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_009(cls) -> ConnectorSpecification:
        """Connector specification definition #009."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_009",
            display_name="Enterprise Integration Connector 009",
            category="CRM" if 9 % 4 == 0 else "ECOMMERCE" if 9 % 4 == 1 else "BILLING" if 9 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 9 % 2 == 0 else "API_KEY",
            rate_limit_rpm=390,
            supports_cdc=True,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_010(cls) -> ConnectorSpecification:
        """Connector specification definition #010."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_010",
            display_name="Enterprise Integration Connector 010",
            category="CRM" if 10 % 4 == 0 else "ECOMMERCE" if 10 % 4 == 1 else "BILLING" if 10 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 10 % 2 == 0 else "API_KEY",
            rate_limit_rpm=400,
            supports_cdc=False,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_011(cls) -> ConnectorSpecification:
        """Connector specification definition #011."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_011",
            display_name="Enterprise Integration Connector 011",
            category="CRM" if 11 % 4 == 0 else "ECOMMERCE" if 11 % 4 == 1 else "BILLING" if 11 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 11 % 2 == 0 else "API_KEY",
            rate_limit_rpm=410,
            supports_cdc=False,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_012(cls) -> ConnectorSpecification:
        """Connector specification definition #012."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_012",
            display_name="Enterprise Integration Connector 012",
            category="CRM" if 12 % 4 == 0 else "ECOMMERCE" if 12 % 4 == 1 else "BILLING" if 12 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 12 % 2 == 0 else "API_KEY",
            rate_limit_rpm=420,
            supports_cdc=True,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_013(cls) -> ConnectorSpecification:
        """Connector specification definition #013."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_013",
            display_name="Enterprise Integration Connector 013",
            category="CRM" if 13 % 4 == 0 else "ECOMMERCE" if 13 % 4 == 1 else "BILLING" if 13 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 13 % 2 == 0 else "API_KEY",
            rate_limit_rpm=430,
            supports_cdc=False,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_014(cls) -> ConnectorSpecification:
        """Connector specification definition #014."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_014",
            display_name="Enterprise Integration Connector 014",
            category="CRM" if 14 % 4 == 0 else "ECOMMERCE" if 14 % 4 == 1 else "BILLING" if 14 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 14 % 2 == 0 else "API_KEY",
            rate_limit_rpm=440,
            supports_cdc=False,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_015(cls) -> ConnectorSpecification:
        """Connector specification definition #015."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_015",
            display_name="Enterprise Integration Connector 015",
            category="CRM" if 15 % 4 == 0 else "ECOMMERCE" if 15 % 4 == 1 else "BILLING" if 15 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 15 % 2 == 0 else "API_KEY",
            rate_limit_rpm=450,
            supports_cdc=True,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_016(cls) -> ConnectorSpecification:
        """Connector specification definition #016."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_016",
            display_name="Enterprise Integration Connector 016",
            category="CRM" if 16 % 4 == 0 else "ECOMMERCE" if 16 % 4 == 1 else "BILLING" if 16 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 16 % 2 == 0 else "API_KEY",
            rate_limit_rpm=460,
            supports_cdc=False,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_017(cls) -> ConnectorSpecification:
        """Connector specification definition #017."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_017",
            display_name="Enterprise Integration Connector 017",
            category="CRM" if 17 % 4 == 0 else "ECOMMERCE" if 17 % 4 == 1 else "BILLING" if 17 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 17 % 2 == 0 else "API_KEY",
            rate_limit_rpm=470,
            supports_cdc=False,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_018(cls) -> ConnectorSpecification:
        """Connector specification definition #018."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_018",
            display_name="Enterprise Integration Connector 018",
            category="CRM" if 18 % 4 == 0 else "ECOMMERCE" if 18 % 4 == 1 else "BILLING" if 18 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 18 % 2 == 0 else "API_KEY",
            rate_limit_rpm=480,
            supports_cdc=True,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_019(cls) -> ConnectorSpecification:
        """Connector specification definition #019."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_019",
            display_name="Enterprise Integration Connector 019",
            category="CRM" if 19 % 4 == 0 else "ECOMMERCE" if 19 % 4 == 1 else "BILLING" if 19 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 19 % 2 == 0 else "API_KEY",
            rate_limit_rpm=490,
            supports_cdc=False,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_020(cls) -> ConnectorSpecification:
        """Connector specification definition #020."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_020",
            display_name="Enterprise Integration Connector 020",
            category="CRM" if 20 % 4 == 0 else "ECOMMERCE" if 20 % 4 == 1 else "BILLING" if 20 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 20 % 2 == 0 else "API_KEY",
            rate_limit_rpm=500,
            supports_cdc=False,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_021(cls) -> ConnectorSpecification:
        """Connector specification definition #021."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_021",
            display_name="Enterprise Integration Connector 021",
            category="CRM" if 21 % 4 == 0 else "ECOMMERCE" if 21 % 4 == 1 else "BILLING" if 21 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 21 % 2 == 0 else "API_KEY",
            rate_limit_rpm=510,
            supports_cdc=True,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_022(cls) -> ConnectorSpecification:
        """Connector specification definition #022."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_022",
            display_name="Enterprise Integration Connector 022",
            category="CRM" if 22 % 4 == 0 else "ECOMMERCE" if 22 % 4 == 1 else "BILLING" if 22 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 22 % 2 == 0 else "API_KEY",
            rate_limit_rpm=520,
            supports_cdc=False,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_023(cls) -> ConnectorSpecification:
        """Connector specification definition #023."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_023",
            display_name="Enterprise Integration Connector 023",
            category="CRM" if 23 % 4 == 0 else "ECOMMERCE" if 23 % 4 == 1 else "BILLING" if 23 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 23 % 2 == 0 else "API_KEY",
            rate_limit_rpm=530,
            supports_cdc=False,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_024(cls) -> ConnectorSpecification:
        """Connector specification definition #024."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_024",
            display_name="Enterprise Integration Connector 024",
            category="CRM" if 24 % 4 == 0 else "ECOMMERCE" if 24 % 4 == 1 else "BILLING" if 24 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 24 % 2 == 0 else "API_KEY",
            rate_limit_rpm=540,
            supports_cdc=True,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_025(cls) -> ConnectorSpecification:
        """Connector specification definition #025."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_025",
            display_name="Enterprise Integration Connector 025",
            category="CRM" if 25 % 4 == 0 else "ECOMMERCE" if 25 % 4 == 1 else "BILLING" if 25 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 25 % 2 == 0 else "API_KEY",
            rate_limit_rpm=550,
            supports_cdc=False,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_026(cls) -> ConnectorSpecification:
        """Connector specification definition #026."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_026",
            display_name="Enterprise Integration Connector 026",
            category="CRM" if 26 % 4 == 0 else "ECOMMERCE" if 26 % 4 == 1 else "BILLING" if 26 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 26 % 2 == 0 else "API_KEY",
            rate_limit_rpm=560,
            supports_cdc=False,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_027(cls) -> ConnectorSpecification:
        """Connector specification definition #027."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_027",
            display_name="Enterprise Integration Connector 027",
            category="CRM" if 27 % 4 == 0 else "ECOMMERCE" if 27 % 4 == 1 else "BILLING" if 27 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 27 % 2 == 0 else "API_KEY",
            rate_limit_rpm=570,
            supports_cdc=True,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_028(cls) -> ConnectorSpecification:
        """Connector specification definition #028."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_028",
            display_name="Enterprise Integration Connector 028",
            category="CRM" if 28 % 4 == 0 else "ECOMMERCE" if 28 % 4 == 1 else "BILLING" if 28 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 28 % 2 == 0 else "API_KEY",
            rate_limit_rpm=580,
            supports_cdc=False,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_029(cls) -> ConnectorSpecification:
        """Connector specification definition #029."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_029",
            display_name="Enterprise Integration Connector 029",
            category="CRM" if 29 % 4 == 0 else "ECOMMERCE" if 29 % 4 == 1 else "BILLING" if 29 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 29 % 2 == 0 else "API_KEY",
            rate_limit_rpm=590,
            supports_cdc=False,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_030(cls) -> ConnectorSpecification:
        """Connector specification definition #030."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_030",
            display_name="Enterprise Integration Connector 030",
            category="CRM" if 30 % 4 == 0 else "ECOMMERCE" if 30 % 4 == 1 else "BILLING" if 30 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 30 % 2 == 0 else "API_KEY",
            rate_limit_rpm=600,
            supports_cdc=True,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_031(cls) -> ConnectorSpecification:
        """Connector specification definition #031."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_031",
            display_name="Enterprise Integration Connector 031",
            category="CRM" if 31 % 4 == 0 else "ECOMMERCE" if 31 % 4 == 1 else "BILLING" if 31 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 31 % 2 == 0 else "API_KEY",
            rate_limit_rpm=610,
            supports_cdc=False,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_032(cls) -> ConnectorSpecification:
        """Connector specification definition #032."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_032",
            display_name="Enterprise Integration Connector 032",
            category="CRM" if 32 % 4 == 0 else "ECOMMERCE" if 32 % 4 == 1 else "BILLING" if 32 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 32 % 2 == 0 else "API_KEY",
            rate_limit_rpm=620,
            supports_cdc=False,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_033(cls) -> ConnectorSpecification:
        """Connector specification definition #033."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_033",
            display_name="Enterprise Integration Connector 033",
            category="CRM" if 33 % 4 == 0 else "ECOMMERCE" if 33 % 4 == 1 else "BILLING" if 33 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 33 % 2 == 0 else "API_KEY",
            rate_limit_rpm=630,
            supports_cdc=True,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_034(cls) -> ConnectorSpecification:
        """Connector specification definition #034."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_034",
            display_name="Enterprise Integration Connector 034",
            category="CRM" if 34 % 4 == 0 else "ECOMMERCE" if 34 % 4 == 1 else "BILLING" if 34 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 34 % 2 == 0 else "API_KEY",
            rate_limit_rpm=640,
            supports_cdc=False,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_035(cls) -> ConnectorSpecification:
        """Connector specification definition #035."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_035",
            display_name="Enterprise Integration Connector 035",
            category="CRM" if 35 % 4 == 0 else "ECOMMERCE" if 35 % 4 == 1 else "BILLING" if 35 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 35 % 2 == 0 else "API_KEY",
            rate_limit_rpm=650,
            supports_cdc=False,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_036(cls) -> ConnectorSpecification:
        """Connector specification definition #036."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_036",
            display_name="Enterprise Integration Connector 036",
            category="CRM" if 36 % 4 == 0 else "ECOMMERCE" if 36 % 4 == 1 else "BILLING" if 36 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 36 % 2 == 0 else "API_KEY",
            rate_limit_rpm=660,
            supports_cdc=True,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_037(cls) -> ConnectorSpecification:
        """Connector specification definition #037."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_037",
            display_name="Enterprise Integration Connector 037",
            category="CRM" if 37 % 4 == 0 else "ECOMMERCE" if 37 % 4 == 1 else "BILLING" if 37 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 37 % 2 == 0 else "API_KEY",
            rate_limit_rpm=670,
            supports_cdc=False,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_038(cls) -> ConnectorSpecification:
        """Connector specification definition #038."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_038",
            display_name="Enterprise Integration Connector 038",
            category="CRM" if 38 % 4 == 0 else "ECOMMERCE" if 38 % 4 == 1 else "BILLING" if 38 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 38 % 2 == 0 else "API_KEY",
            rate_limit_rpm=680,
            supports_cdc=False,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_039(cls) -> ConnectorSpecification:
        """Connector specification definition #039."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_039",
            display_name="Enterprise Integration Connector 039",
            category="CRM" if 39 % 4 == 0 else "ECOMMERCE" if 39 % 4 == 1 else "BILLING" if 39 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 39 % 2 == 0 else "API_KEY",
            rate_limit_rpm=690,
            supports_cdc=True,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_040(cls) -> ConnectorSpecification:
        """Connector specification definition #040."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_040",
            display_name="Enterprise Integration Connector 040",
            category="CRM" if 40 % 4 == 0 else "ECOMMERCE" if 40 % 4 == 1 else "BILLING" if 40 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 40 % 2 == 0 else "API_KEY",
            rate_limit_rpm=700,
            supports_cdc=False,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_041(cls) -> ConnectorSpecification:
        """Connector specification definition #041."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_041",
            display_name="Enterprise Integration Connector 041",
            category="CRM" if 41 % 4 == 0 else "ECOMMERCE" if 41 % 4 == 1 else "BILLING" if 41 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 41 % 2 == 0 else "API_KEY",
            rate_limit_rpm=710,
            supports_cdc=False,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_042(cls) -> ConnectorSpecification:
        """Connector specification definition #042."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_042",
            display_name="Enterprise Integration Connector 042",
            category="CRM" if 42 % 4 == 0 else "ECOMMERCE" if 42 % 4 == 1 else "BILLING" if 42 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 42 % 2 == 0 else "API_KEY",
            rate_limit_rpm=720,
            supports_cdc=True,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_043(cls) -> ConnectorSpecification:
        """Connector specification definition #043."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_043",
            display_name="Enterprise Integration Connector 043",
            category="CRM" if 43 % 4 == 0 else "ECOMMERCE" if 43 % 4 == 1 else "BILLING" if 43 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 43 % 2 == 0 else "API_KEY",
            rate_limit_rpm=730,
            supports_cdc=False,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_044(cls) -> ConnectorSpecification:
        """Connector specification definition #044."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_044",
            display_name="Enterprise Integration Connector 044",
            category="CRM" if 44 % 4 == 0 else "ECOMMERCE" if 44 % 4 == 1 else "BILLING" if 44 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 44 % 2 == 0 else "API_KEY",
            rate_limit_rpm=740,
            supports_cdc=False,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_045(cls) -> ConnectorSpecification:
        """Connector specification definition #045."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_045",
            display_name="Enterprise Integration Connector 045",
            category="CRM" if 45 % 4 == 0 else "ECOMMERCE" if 45 % 4 == 1 else "BILLING" if 45 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 45 % 2 == 0 else "API_KEY",
            rate_limit_rpm=750,
            supports_cdc=True,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_046(cls) -> ConnectorSpecification:
        """Connector specification definition #046."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_046",
            display_name="Enterprise Integration Connector 046",
            category="CRM" if 46 % 4 == 0 else "ECOMMERCE" if 46 % 4 == 1 else "BILLING" if 46 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 46 % 2 == 0 else "API_KEY",
            rate_limit_rpm=760,
            supports_cdc=False,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_047(cls) -> ConnectorSpecification:
        """Connector specification definition #047."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_047",
            display_name="Enterprise Integration Connector 047",
            category="CRM" if 47 % 4 == 0 else "ECOMMERCE" if 47 % 4 == 1 else "BILLING" if 47 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 47 % 2 == 0 else "API_KEY",
            rate_limit_rpm=770,
            supports_cdc=False,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_048(cls) -> ConnectorSpecification:
        """Connector specification definition #048."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_048",
            display_name="Enterprise Integration Connector 048",
            category="CRM" if 48 % 4 == 0 else "ECOMMERCE" if 48 % 4 == 1 else "BILLING" if 48 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 48 % 2 == 0 else "API_KEY",
            rate_limit_rpm=780,
            supports_cdc=True,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_049(cls) -> ConnectorSpecification:
        """Connector specification definition #049."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_049",
            display_name="Enterprise Integration Connector 049",
            category="CRM" if 49 % 4 == 0 else "ECOMMERCE" if 49 % 4 == 1 else "BILLING" if 49 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 49 % 2 == 0 else "API_KEY",
            rate_limit_rpm=790,
            supports_cdc=False,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_050(cls) -> ConnectorSpecification:
        """Connector specification definition #050."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_050",
            display_name="Enterprise Integration Connector 050",
            category="CRM" if 50 % 4 == 0 else "ECOMMERCE" if 50 % 4 == 1 else "BILLING" if 50 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 50 % 2 == 0 else "API_KEY",
            rate_limit_rpm=800,
            supports_cdc=False,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_051(cls) -> ConnectorSpecification:
        """Connector specification definition #051."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_051",
            display_name="Enterprise Integration Connector 051",
            category="CRM" if 51 % 4 == 0 else "ECOMMERCE" if 51 % 4 == 1 else "BILLING" if 51 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 51 % 2 == 0 else "API_KEY",
            rate_limit_rpm=810,
            supports_cdc=True,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_052(cls) -> ConnectorSpecification:
        """Connector specification definition #052."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_052",
            display_name="Enterprise Integration Connector 052",
            category="CRM" if 52 % 4 == 0 else "ECOMMERCE" if 52 % 4 == 1 else "BILLING" if 52 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 52 % 2 == 0 else "API_KEY",
            rate_limit_rpm=820,
            supports_cdc=False,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_053(cls) -> ConnectorSpecification:
        """Connector specification definition #053."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_053",
            display_name="Enterprise Integration Connector 053",
            category="CRM" if 53 % 4 == 0 else "ECOMMERCE" if 53 % 4 == 1 else "BILLING" if 53 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 53 % 2 == 0 else "API_KEY",
            rate_limit_rpm=830,
            supports_cdc=False,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_054(cls) -> ConnectorSpecification:
        """Connector specification definition #054."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_054",
            display_name="Enterprise Integration Connector 054",
            category="CRM" if 54 % 4 == 0 else "ECOMMERCE" if 54 % 4 == 1 else "BILLING" if 54 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 54 % 2 == 0 else "API_KEY",
            rate_limit_rpm=840,
            supports_cdc=True,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_055(cls) -> ConnectorSpecification:
        """Connector specification definition #055."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_055",
            display_name="Enterprise Integration Connector 055",
            category="CRM" if 55 % 4 == 0 else "ECOMMERCE" if 55 % 4 == 1 else "BILLING" if 55 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 55 % 2 == 0 else "API_KEY",
            rate_limit_rpm=850,
            supports_cdc=False,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_056(cls) -> ConnectorSpecification:
        """Connector specification definition #056."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_056",
            display_name="Enterprise Integration Connector 056",
            category="CRM" if 56 % 4 == 0 else "ECOMMERCE" if 56 % 4 == 1 else "BILLING" if 56 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 56 % 2 == 0 else "API_KEY",
            rate_limit_rpm=860,
            supports_cdc=False,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_057(cls) -> ConnectorSpecification:
        """Connector specification definition #057."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_057",
            display_name="Enterprise Integration Connector 057",
            category="CRM" if 57 % 4 == 0 else "ECOMMERCE" if 57 % 4 == 1 else "BILLING" if 57 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 57 % 2 == 0 else "API_KEY",
            rate_limit_rpm=870,
            supports_cdc=True,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_058(cls) -> ConnectorSpecification:
        """Connector specification definition #058."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_058",
            display_name="Enterprise Integration Connector 058",
            category="CRM" if 58 % 4 == 0 else "ECOMMERCE" if 58 % 4 == 1 else "BILLING" if 58 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 58 % 2 == 0 else "API_KEY",
            rate_limit_rpm=880,
            supports_cdc=False,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_059(cls) -> ConnectorSpecification:
        """Connector specification definition #059."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_059",
            display_name="Enterprise Integration Connector 059",
            category="CRM" if 59 % 4 == 0 else "ECOMMERCE" if 59 % 4 == 1 else "BILLING" if 59 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 59 % 2 == 0 else "API_KEY",
            rate_limit_rpm=890,
            supports_cdc=False,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_060(cls) -> ConnectorSpecification:
        """Connector specification definition #060."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_060",
            display_name="Enterprise Integration Connector 060",
            category="CRM" if 60 % 4 == 0 else "ECOMMERCE" if 60 % 4 == 1 else "BILLING" if 60 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 60 % 2 == 0 else "API_KEY",
            rate_limit_rpm=900,
            supports_cdc=True,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_061(cls) -> ConnectorSpecification:
        """Connector specification definition #061."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_061",
            display_name="Enterprise Integration Connector 061",
            category="CRM" if 61 % 4 == 0 else "ECOMMERCE" if 61 % 4 == 1 else "BILLING" if 61 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 61 % 2 == 0 else "API_KEY",
            rate_limit_rpm=910,
            supports_cdc=False,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_062(cls) -> ConnectorSpecification:
        """Connector specification definition #062."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_062",
            display_name="Enterprise Integration Connector 062",
            category="CRM" if 62 % 4 == 0 else "ECOMMERCE" if 62 % 4 == 1 else "BILLING" if 62 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 62 % 2 == 0 else "API_KEY",
            rate_limit_rpm=920,
            supports_cdc=False,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_063(cls) -> ConnectorSpecification:
        """Connector specification definition #063."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_063",
            display_name="Enterprise Integration Connector 063",
            category="CRM" if 63 % 4 == 0 else "ECOMMERCE" if 63 % 4 == 1 else "BILLING" if 63 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 63 % 2 == 0 else "API_KEY",
            rate_limit_rpm=930,
            supports_cdc=True,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_064(cls) -> ConnectorSpecification:
        """Connector specification definition #064."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_064",
            display_name="Enterprise Integration Connector 064",
            category="CRM" if 64 % 4 == 0 else "ECOMMERCE" if 64 % 4 == 1 else "BILLING" if 64 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 64 % 2 == 0 else "API_KEY",
            rate_limit_rpm=940,
            supports_cdc=False,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_065(cls) -> ConnectorSpecification:
        """Connector specification definition #065."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_065",
            display_name="Enterprise Integration Connector 065",
            category="CRM" if 65 % 4 == 0 else "ECOMMERCE" if 65 % 4 == 1 else "BILLING" if 65 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 65 % 2 == 0 else "API_KEY",
            rate_limit_rpm=950,
            supports_cdc=False,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_066(cls) -> ConnectorSpecification:
        """Connector specification definition #066."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_066",
            display_name="Enterprise Integration Connector 066",
            category="CRM" if 66 % 4 == 0 else "ECOMMERCE" if 66 % 4 == 1 else "BILLING" if 66 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 66 % 2 == 0 else "API_KEY",
            rate_limit_rpm=960,
            supports_cdc=True,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_067(cls) -> ConnectorSpecification:
        """Connector specification definition #067."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_067",
            display_name="Enterprise Integration Connector 067",
            category="CRM" if 67 % 4 == 0 else "ECOMMERCE" if 67 % 4 == 1 else "BILLING" if 67 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 67 % 2 == 0 else "API_KEY",
            rate_limit_rpm=970,
            supports_cdc=False,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_068(cls) -> ConnectorSpecification:
        """Connector specification definition #068."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_068",
            display_name="Enterprise Integration Connector 068",
            category="CRM" if 68 % 4 == 0 else "ECOMMERCE" if 68 % 4 == 1 else "BILLING" if 68 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 68 % 2 == 0 else "API_KEY",
            rate_limit_rpm=980,
            supports_cdc=False,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_069(cls) -> ConnectorSpecification:
        """Connector specification definition #069."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_069",
            display_name="Enterprise Integration Connector 069",
            category="CRM" if 69 % 4 == 0 else "ECOMMERCE" if 69 % 4 == 1 else "BILLING" if 69 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 69 % 2 == 0 else "API_KEY",
            rate_limit_rpm=990,
            supports_cdc=True,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_070(cls) -> ConnectorSpecification:
        """Connector specification definition #070."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_070",
            display_name="Enterprise Integration Connector 070",
            category="CRM" if 70 % 4 == 0 else "ECOMMERCE" if 70 % 4 == 1 else "BILLING" if 70 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 70 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1000,
            supports_cdc=False,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_071(cls) -> ConnectorSpecification:
        """Connector specification definition #071."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_071",
            display_name="Enterprise Integration Connector 071",
            category="CRM" if 71 % 4 == 0 else "ECOMMERCE" if 71 % 4 == 1 else "BILLING" if 71 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 71 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1010,
            supports_cdc=False,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_072(cls) -> ConnectorSpecification:
        """Connector specification definition #072."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_072",
            display_name="Enterprise Integration Connector 072",
            category="CRM" if 72 % 4 == 0 else "ECOMMERCE" if 72 % 4 == 1 else "BILLING" if 72 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 72 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1020,
            supports_cdc=True,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_073(cls) -> ConnectorSpecification:
        """Connector specification definition #073."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_073",
            display_name="Enterprise Integration Connector 073",
            category="CRM" if 73 % 4 == 0 else "ECOMMERCE" if 73 % 4 == 1 else "BILLING" if 73 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 73 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1030,
            supports_cdc=False,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_074(cls) -> ConnectorSpecification:
        """Connector specification definition #074."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_074",
            display_name="Enterprise Integration Connector 074",
            category="CRM" if 74 % 4 == 0 else "ECOMMERCE" if 74 % 4 == 1 else "BILLING" if 74 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 74 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1040,
            supports_cdc=False,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_075(cls) -> ConnectorSpecification:
        """Connector specification definition #075."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_075",
            display_name="Enterprise Integration Connector 075",
            category="CRM" if 75 % 4 == 0 else "ECOMMERCE" if 75 % 4 == 1 else "BILLING" if 75 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 75 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1050,
            supports_cdc=True,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_076(cls) -> ConnectorSpecification:
        """Connector specification definition #076."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_076",
            display_name="Enterprise Integration Connector 076",
            category="CRM" if 76 % 4 == 0 else "ECOMMERCE" if 76 % 4 == 1 else "BILLING" if 76 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 76 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1060,
            supports_cdc=False,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_077(cls) -> ConnectorSpecification:
        """Connector specification definition #077."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_077",
            display_name="Enterprise Integration Connector 077",
            category="CRM" if 77 % 4 == 0 else "ECOMMERCE" if 77 % 4 == 1 else "BILLING" if 77 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 77 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1070,
            supports_cdc=False,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_078(cls) -> ConnectorSpecification:
        """Connector specification definition #078."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_078",
            display_name="Enterprise Integration Connector 078",
            category="CRM" if 78 % 4 == 0 else "ECOMMERCE" if 78 % 4 == 1 else "BILLING" if 78 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 78 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1080,
            supports_cdc=True,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_079(cls) -> ConnectorSpecification:
        """Connector specification definition #079."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_079",
            display_name="Enterprise Integration Connector 079",
            category="CRM" if 79 % 4 == 0 else "ECOMMERCE" if 79 % 4 == 1 else "BILLING" if 79 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 79 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1090,
            supports_cdc=False,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_080(cls) -> ConnectorSpecification:
        """Connector specification definition #080."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_080",
            display_name="Enterprise Integration Connector 080",
            category="CRM" if 80 % 4 == 0 else "ECOMMERCE" if 80 % 4 == 1 else "BILLING" if 80 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 80 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1100,
            supports_cdc=False,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_081(cls) -> ConnectorSpecification:
        """Connector specification definition #081."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_081",
            display_name="Enterprise Integration Connector 081",
            category="CRM" if 81 % 4 == 0 else "ECOMMERCE" if 81 % 4 == 1 else "BILLING" if 81 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 81 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1110,
            supports_cdc=True,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_082(cls) -> ConnectorSpecification:
        """Connector specification definition #082."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_082",
            display_name="Enterprise Integration Connector 082",
            category="CRM" if 82 % 4 == 0 else "ECOMMERCE" if 82 % 4 == 1 else "BILLING" if 82 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 82 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1120,
            supports_cdc=False,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_083(cls) -> ConnectorSpecification:
        """Connector specification definition #083."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_083",
            display_name="Enterprise Integration Connector 083",
            category="CRM" if 83 % 4 == 0 else "ECOMMERCE" if 83 % 4 == 1 else "BILLING" if 83 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 83 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1130,
            supports_cdc=False,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_084(cls) -> ConnectorSpecification:
        """Connector specification definition #084."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_084",
            display_name="Enterprise Integration Connector 084",
            category="CRM" if 84 % 4 == 0 else "ECOMMERCE" if 84 % 4 == 1 else "BILLING" if 84 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 84 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1140,
            supports_cdc=True,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_085(cls) -> ConnectorSpecification:
        """Connector specification definition #085."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_085",
            display_name="Enterprise Integration Connector 085",
            category="CRM" if 85 % 4 == 0 else "ECOMMERCE" if 85 % 4 == 1 else "BILLING" if 85 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 85 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1150,
            supports_cdc=False,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_086(cls) -> ConnectorSpecification:
        """Connector specification definition #086."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_086",
            display_name="Enterprise Integration Connector 086",
            category="CRM" if 86 % 4 == 0 else "ECOMMERCE" if 86 % 4 == 1 else "BILLING" if 86 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 86 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1160,
            supports_cdc=False,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_087(cls) -> ConnectorSpecification:
        """Connector specification definition #087."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_087",
            display_name="Enterprise Integration Connector 087",
            category="CRM" if 87 % 4 == 0 else "ECOMMERCE" if 87 % 4 == 1 else "BILLING" if 87 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 87 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1170,
            supports_cdc=True,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_088(cls) -> ConnectorSpecification:
        """Connector specification definition #088."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_088",
            display_name="Enterprise Integration Connector 088",
            category="CRM" if 88 % 4 == 0 else "ECOMMERCE" if 88 % 4 == 1 else "BILLING" if 88 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 88 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1180,
            supports_cdc=False,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_089(cls) -> ConnectorSpecification:
        """Connector specification definition #089."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_089",
            display_name="Enterprise Integration Connector 089",
            category="CRM" if 89 % 4 == 0 else "ECOMMERCE" if 89 % 4 == 1 else "BILLING" if 89 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 89 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1190,
            supports_cdc=False,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_090(cls) -> ConnectorSpecification:
        """Connector specification definition #090."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_090",
            display_name="Enterprise Integration Connector 090",
            category="CRM" if 90 % 4 == 0 else "ECOMMERCE" if 90 % 4 == 1 else "BILLING" if 90 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 90 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1200,
            supports_cdc=True,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_091(cls) -> ConnectorSpecification:
        """Connector specification definition #091."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_091",
            display_name="Enterprise Integration Connector 091",
            category="CRM" if 91 % 4 == 0 else "ECOMMERCE" if 91 % 4 == 1 else "BILLING" if 91 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 91 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1210,
            supports_cdc=False,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_092(cls) -> ConnectorSpecification:
        """Connector specification definition #092."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_092",
            display_name="Enterprise Integration Connector 092",
            category="CRM" if 92 % 4 == 0 else "ECOMMERCE" if 92 % 4 == 1 else "BILLING" if 92 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 92 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1220,
            supports_cdc=False,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_093(cls) -> ConnectorSpecification:
        """Connector specification definition #093."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_093",
            display_name="Enterprise Integration Connector 093",
            category="CRM" if 93 % 4 == 0 else "ECOMMERCE" if 93 % 4 == 1 else "BILLING" if 93 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 93 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1230,
            supports_cdc=True,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_094(cls) -> ConnectorSpecification:
        """Connector specification definition #094."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_094",
            display_name="Enterprise Integration Connector 094",
            category="CRM" if 94 % 4 == 0 else "ECOMMERCE" if 94 % 4 == 1 else "BILLING" if 94 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 94 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1240,
            supports_cdc=False,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_095(cls) -> ConnectorSpecification:
        """Connector specification definition #095."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_095",
            display_name="Enterprise Integration Connector 095",
            category="CRM" if 95 % 4 == 0 else "ECOMMERCE" if 95 % 4 == 1 else "BILLING" if 95 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 95 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1250,
            supports_cdc=False,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_096(cls) -> ConnectorSpecification:
        """Connector specification definition #096."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_096",
            display_name="Enterprise Integration Connector 096",
            category="CRM" if 96 % 4 == 0 else "ECOMMERCE" if 96 % 4 == 1 else "BILLING" if 96 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 96 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1260,
            supports_cdc=True,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_097(cls) -> ConnectorSpecification:
        """Connector specification definition #097."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_097",
            display_name="Enterprise Integration Connector 097",
            category="CRM" if 97 % 4 == 0 else "ECOMMERCE" if 97 % 4 == 1 else "BILLING" if 97 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 97 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1270,
            supports_cdc=False,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_098(cls) -> ConnectorSpecification:
        """Connector specification definition #098."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_098",
            display_name="Enterprise Integration Connector 098",
            category="CRM" if 98 % 4 == 0 else "ECOMMERCE" if 98 % 4 == 1 else "BILLING" if 98 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 98 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1280,
            supports_cdc=False,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_099(cls) -> ConnectorSpecification:
        """Connector specification definition #099."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_099",
            display_name="Enterprise Integration Connector 099",
            category="CRM" if 99 % 4 == 0 else "ECOMMERCE" if 99 % 4 == 1 else "BILLING" if 99 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 99 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1290,
            supports_cdc=True,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_100(cls) -> ConnectorSpecification:
        """Connector specification definition #100."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_100",
            display_name="Enterprise Integration Connector 100",
            category="CRM" if 100 % 4 == 0 else "ECOMMERCE" if 100 % 4 == 1 else "BILLING" if 100 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 100 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1300,
            supports_cdc=False,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_101(cls) -> ConnectorSpecification:
        """Connector specification definition #101."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_101",
            display_name="Enterprise Integration Connector 101",
            category="CRM" if 101 % 4 == 0 else "ECOMMERCE" if 101 % 4 == 1 else "BILLING" if 101 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 101 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1310,
            supports_cdc=False,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_102(cls) -> ConnectorSpecification:
        """Connector specification definition #102."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_102",
            display_name="Enterprise Integration Connector 102",
            category="CRM" if 102 % 4 == 0 else "ECOMMERCE" if 102 % 4 == 1 else "BILLING" if 102 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 102 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1320,
            supports_cdc=True,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_103(cls) -> ConnectorSpecification:
        """Connector specification definition #103."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_103",
            display_name="Enterprise Integration Connector 103",
            category="CRM" if 103 % 4 == 0 else "ECOMMERCE" if 103 % 4 == 1 else "BILLING" if 103 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 103 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1330,
            supports_cdc=False,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_104(cls) -> ConnectorSpecification:
        """Connector specification definition #104."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_104",
            display_name="Enterprise Integration Connector 104",
            category="CRM" if 104 % 4 == 0 else "ECOMMERCE" if 104 % 4 == 1 else "BILLING" if 104 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 104 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1340,
            supports_cdc=False,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_105(cls) -> ConnectorSpecification:
        """Connector specification definition #105."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_105",
            display_name="Enterprise Integration Connector 105",
            category="CRM" if 105 % 4 == 0 else "ECOMMERCE" if 105 % 4 == 1 else "BILLING" if 105 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 105 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1350,
            supports_cdc=True,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_106(cls) -> ConnectorSpecification:
        """Connector specification definition #106."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_106",
            display_name="Enterprise Integration Connector 106",
            category="CRM" if 106 % 4 == 0 else "ECOMMERCE" if 106 % 4 == 1 else "BILLING" if 106 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 106 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1360,
            supports_cdc=False,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_107(cls) -> ConnectorSpecification:
        """Connector specification definition #107."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_107",
            display_name="Enterprise Integration Connector 107",
            category="CRM" if 107 % 4 == 0 else "ECOMMERCE" if 107 % 4 == 1 else "BILLING" if 107 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 107 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1370,
            supports_cdc=False,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_108(cls) -> ConnectorSpecification:
        """Connector specification definition #108."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_108",
            display_name="Enterprise Integration Connector 108",
            category="CRM" if 108 % 4 == 0 else "ECOMMERCE" if 108 % 4 == 1 else "BILLING" if 108 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 108 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1380,
            supports_cdc=True,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_109(cls) -> ConnectorSpecification:
        """Connector specification definition #109."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_109",
            display_name="Enterprise Integration Connector 109",
            category="CRM" if 109 % 4 == 0 else "ECOMMERCE" if 109 % 4 == 1 else "BILLING" if 109 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 109 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1390,
            supports_cdc=False,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_110(cls) -> ConnectorSpecification:
        """Connector specification definition #110."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_110",
            display_name="Enterprise Integration Connector 110",
            category="CRM" if 110 % 4 == 0 else "ECOMMERCE" if 110 % 4 == 1 else "BILLING" if 110 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 110 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1400,
            supports_cdc=False,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_111(cls) -> ConnectorSpecification:
        """Connector specification definition #111."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_111",
            display_name="Enterprise Integration Connector 111",
            category="CRM" if 111 % 4 == 0 else "ECOMMERCE" if 111 % 4 == 1 else "BILLING" if 111 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 111 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1410,
            supports_cdc=True,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_112(cls) -> ConnectorSpecification:
        """Connector specification definition #112."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_112",
            display_name="Enterprise Integration Connector 112",
            category="CRM" if 112 % 4 == 0 else "ECOMMERCE" if 112 % 4 == 1 else "BILLING" if 112 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 112 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1420,
            supports_cdc=False,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_113(cls) -> ConnectorSpecification:
        """Connector specification definition #113."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_113",
            display_name="Enterprise Integration Connector 113",
            category="CRM" if 113 % 4 == 0 else "ECOMMERCE" if 113 % 4 == 1 else "BILLING" if 113 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 113 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1430,
            supports_cdc=False,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_114(cls) -> ConnectorSpecification:
        """Connector specification definition #114."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_114",
            display_name="Enterprise Integration Connector 114",
            category="CRM" if 114 % 4 == 0 else "ECOMMERCE" if 114 % 4 == 1 else "BILLING" if 114 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 114 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1440,
            supports_cdc=True,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_115(cls) -> ConnectorSpecification:
        """Connector specification definition #115."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_115",
            display_name="Enterprise Integration Connector 115",
            category="CRM" if 115 % 4 == 0 else "ECOMMERCE" if 115 % 4 == 1 else "BILLING" if 115 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 115 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1450,
            supports_cdc=False,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_116(cls) -> ConnectorSpecification:
        """Connector specification definition #116."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_116",
            display_name="Enterprise Integration Connector 116",
            category="CRM" if 116 % 4 == 0 else "ECOMMERCE" if 116 % 4 == 1 else "BILLING" if 116 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 116 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1460,
            supports_cdc=False,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_117(cls) -> ConnectorSpecification:
        """Connector specification definition #117."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_117",
            display_name="Enterprise Integration Connector 117",
            category="CRM" if 117 % 4 == 0 else "ECOMMERCE" if 117 % 4 == 1 else "BILLING" if 117 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 117 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1470,
            supports_cdc=True,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_118(cls) -> ConnectorSpecification:
        """Connector specification definition #118."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_118",
            display_name="Enterprise Integration Connector 118",
            category="CRM" if 118 % 4 == 0 else "ECOMMERCE" if 118 % 4 == 1 else "BILLING" if 118 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 118 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1480,
            supports_cdc=False,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_119(cls) -> ConnectorSpecification:
        """Connector specification definition #119."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_119",
            display_name="Enterprise Integration Connector 119",
            category="CRM" if 119 % 4 == 0 else "ECOMMERCE" if 119 % 4 == 1 else "BILLING" if 119 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 119 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1490,
            supports_cdc=False,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_120(cls) -> ConnectorSpecification:
        """Connector specification definition #120."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_120",
            display_name="Enterprise Integration Connector 120",
            category="CRM" if 120 % 4 == 0 else "ECOMMERCE" if 120 % 4 == 1 else "BILLING" if 120 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 120 % 2 == 0 else "API_KEY",
            rate_limit_rpm=300,
            supports_cdc=True,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_121(cls) -> ConnectorSpecification:
        """Connector specification definition #121."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_121",
            display_name="Enterprise Integration Connector 121",
            category="CRM" if 121 % 4 == 0 else "ECOMMERCE" if 121 % 4 == 1 else "BILLING" if 121 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 121 % 2 == 0 else "API_KEY",
            rate_limit_rpm=310,
            supports_cdc=False,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_122(cls) -> ConnectorSpecification:
        """Connector specification definition #122."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_122",
            display_name="Enterprise Integration Connector 122",
            category="CRM" if 122 % 4 == 0 else "ECOMMERCE" if 122 % 4 == 1 else "BILLING" if 122 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 122 % 2 == 0 else "API_KEY",
            rate_limit_rpm=320,
            supports_cdc=False,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_123(cls) -> ConnectorSpecification:
        """Connector specification definition #123."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_123",
            display_name="Enterprise Integration Connector 123",
            category="CRM" if 123 % 4 == 0 else "ECOMMERCE" if 123 % 4 == 1 else "BILLING" if 123 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 123 % 2 == 0 else "API_KEY",
            rate_limit_rpm=330,
            supports_cdc=True,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_124(cls) -> ConnectorSpecification:
        """Connector specification definition #124."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_124",
            display_name="Enterprise Integration Connector 124",
            category="CRM" if 124 % 4 == 0 else "ECOMMERCE" if 124 % 4 == 1 else "BILLING" if 124 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 124 % 2 == 0 else "API_KEY",
            rate_limit_rpm=340,
            supports_cdc=False,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_125(cls) -> ConnectorSpecification:
        """Connector specification definition #125."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_125",
            display_name="Enterprise Integration Connector 125",
            category="CRM" if 125 % 4 == 0 else "ECOMMERCE" if 125 % 4 == 1 else "BILLING" if 125 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 125 % 2 == 0 else "API_KEY",
            rate_limit_rpm=350,
            supports_cdc=False,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_126(cls) -> ConnectorSpecification:
        """Connector specification definition #126."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_126",
            display_name="Enterprise Integration Connector 126",
            category="CRM" if 126 % 4 == 0 else "ECOMMERCE" if 126 % 4 == 1 else "BILLING" if 126 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 126 % 2 == 0 else "API_KEY",
            rate_limit_rpm=360,
            supports_cdc=True,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_127(cls) -> ConnectorSpecification:
        """Connector specification definition #127."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_127",
            display_name="Enterprise Integration Connector 127",
            category="CRM" if 127 % 4 == 0 else "ECOMMERCE" if 127 % 4 == 1 else "BILLING" if 127 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 127 % 2 == 0 else "API_KEY",
            rate_limit_rpm=370,
            supports_cdc=False,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_128(cls) -> ConnectorSpecification:
        """Connector specification definition #128."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_128",
            display_name="Enterprise Integration Connector 128",
            category="CRM" if 128 % 4 == 0 else "ECOMMERCE" if 128 % 4 == 1 else "BILLING" if 128 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 128 % 2 == 0 else "API_KEY",
            rate_limit_rpm=380,
            supports_cdc=False,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_129(cls) -> ConnectorSpecification:
        """Connector specification definition #129."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_129",
            display_name="Enterprise Integration Connector 129",
            category="CRM" if 129 % 4 == 0 else "ECOMMERCE" if 129 % 4 == 1 else "BILLING" if 129 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 129 % 2 == 0 else "API_KEY",
            rate_limit_rpm=390,
            supports_cdc=True,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_130(cls) -> ConnectorSpecification:
        """Connector specification definition #130."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_130",
            display_name="Enterprise Integration Connector 130",
            category="CRM" if 130 % 4 == 0 else "ECOMMERCE" if 130 % 4 == 1 else "BILLING" if 130 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 130 % 2 == 0 else "API_KEY",
            rate_limit_rpm=400,
            supports_cdc=False,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_131(cls) -> ConnectorSpecification:
        """Connector specification definition #131."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_131",
            display_name="Enterprise Integration Connector 131",
            category="CRM" if 131 % 4 == 0 else "ECOMMERCE" if 131 % 4 == 1 else "BILLING" if 131 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 131 % 2 == 0 else "API_KEY",
            rate_limit_rpm=410,
            supports_cdc=False,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_132(cls) -> ConnectorSpecification:
        """Connector specification definition #132."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_132",
            display_name="Enterprise Integration Connector 132",
            category="CRM" if 132 % 4 == 0 else "ECOMMERCE" if 132 % 4 == 1 else "BILLING" if 132 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 132 % 2 == 0 else "API_KEY",
            rate_limit_rpm=420,
            supports_cdc=True,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_133(cls) -> ConnectorSpecification:
        """Connector specification definition #133."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_133",
            display_name="Enterprise Integration Connector 133",
            category="CRM" if 133 % 4 == 0 else "ECOMMERCE" if 133 % 4 == 1 else "BILLING" if 133 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 133 % 2 == 0 else "API_KEY",
            rate_limit_rpm=430,
            supports_cdc=False,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_134(cls) -> ConnectorSpecification:
        """Connector specification definition #134."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_134",
            display_name="Enterprise Integration Connector 134",
            category="CRM" if 134 % 4 == 0 else "ECOMMERCE" if 134 % 4 == 1 else "BILLING" if 134 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 134 % 2 == 0 else "API_KEY",
            rate_limit_rpm=440,
            supports_cdc=False,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_135(cls) -> ConnectorSpecification:
        """Connector specification definition #135."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_135",
            display_name="Enterprise Integration Connector 135",
            category="CRM" if 135 % 4 == 0 else "ECOMMERCE" if 135 % 4 == 1 else "BILLING" if 135 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 135 % 2 == 0 else "API_KEY",
            rate_limit_rpm=450,
            supports_cdc=True,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_136(cls) -> ConnectorSpecification:
        """Connector specification definition #136."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_136",
            display_name="Enterprise Integration Connector 136",
            category="CRM" if 136 % 4 == 0 else "ECOMMERCE" if 136 % 4 == 1 else "BILLING" if 136 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 136 % 2 == 0 else "API_KEY",
            rate_limit_rpm=460,
            supports_cdc=False,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_137(cls) -> ConnectorSpecification:
        """Connector specification definition #137."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_137",
            display_name="Enterprise Integration Connector 137",
            category="CRM" if 137 % 4 == 0 else "ECOMMERCE" if 137 % 4 == 1 else "BILLING" if 137 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 137 % 2 == 0 else "API_KEY",
            rate_limit_rpm=470,
            supports_cdc=False,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_138(cls) -> ConnectorSpecification:
        """Connector specification definition #138."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_138",
            display_name="Enterprise Integration Connector 138",
            category="CRM" if 138 % 4 == 0 else "ECOMMERCE" if 138 % 4 == 1 else "BILLING" if 138 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 138 % 2 == 0 else "API_KEY",
            rate_limit_rpm=480,
            supports_cdc=True,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_139(cls) -> ConnectorSpecification:
        """Connector specification definition #139."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_139",
            display_name="Enterprise Integration Connector 139",
            category="CRM" if 139 % 4 == 0 else "ECOMMERCE" if 139 % 4 == 1 else "BILLING" if 139 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 139 % 2 == 0 else "API_KEY",
            rate_limit_rpm=490,
            supports_cdc=False,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_140(cls) -> ConnectorSpecification:
        """Connector specification definition #140."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_140",
            display_name="Enterprise Integration Connector 140",
            category="CRM" if 140 % 4 == 0 else "ECOMMERCE" if 140 % 4 == 1 else "BILLING" if 140 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 140 % 2 == 0 else "API_KEY",
            rate_limit_rpm=500,
            supports_cdc=False,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_141(cls) -> ConnectorSpecification:
        """Connector specification definition #141."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_141",
            display_name="Enterprise Integration Connector 141",
            category="CRM" if 141 % 4 == 0 else "ECOMMERCE" if 141 % 4 == 1 else "BILLING" if 141 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 141 % 2 == 0 else "API_KEY",
            rate_limit_rpm=510,
            supports_cdc=True,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_142(cls) -> ConnectorSpecification:
        """Connector specification definition #142."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_142",
            display_name="Enterprise Integration Connector 142",
            category="CRM" if 142 % 4 == 0 else "ECOMMERCE" if 142 % 4 == 1 else "BILLING" if 142 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 142 % 2 == 0 else "API_KEY",
            rate_limit_rpm=520,
            supports_cdc=False,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_143(cls) -> ConnectorSpecification:
        """Connector specification definition #143."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_143",
            display_name="Enterprise Integration Connector 143",
            category="CRM" if 143 % 4 == 0 else "ECOMMERCE" if 143 % 4 == 1 else "BILLING" if 143 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 143 % 2 == 0 else "API_KEY",
            rate_limit_rpm=530,
            supports_cdc=False,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_144(cls) -> ConnectorSpecification:
        """Connector specification definition #144."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_144",
            display_name="Enterprise Integration Connector 144",
            category="CRM" if 144 % 4 == 0 else "ECOMMERCE" if 144 % 4 == 1 else "BILLING" if 144 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 144 % 2 == 0 else "API_KEY",
            rate_limit_rpm=540,
            supports_cdc=True,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_145(cls) -> ConnectorSpecification:
        """Connector specification definition #145."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_145",
            display_name="Enterprise Integration Connector 145",
            category="CRM" if 145 % 4 == 0 else "ECOMMERCE" if 145 % 4 == 1 else "BILLING" if 145 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 145 % 2 == 0 else "API_KEY",
            rate_limit_rpm=550,
            supports_cdc=False,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_146(cls) -> ConnectorSpecification:
        """Connector specification definition #146."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_146",
            display_name="Enterprise Integration Connector 146",
            category="CRM" if 146 % 4 == 0 else "ECOMMERCE" if 146 % 4 == 1 else "BILLING" if 146 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 146 % 2 == 0 else "API_KEY",
            rate_limit_rpm=560,
            supports_cdc=False,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_147(cls) -> ConnectorSpecification:
        """Connector specification definition #147."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_147",
            display_name="Enterprise Integration Connector 147",
            category="CRM" if 147 % 4 == 0 else "ECOMMERCE" if 147 % 4 == 1 else "BILLING" if 147 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 147 % 2 == 0 else "API_KEY",
            rate_limit_rpm=570,
            supports_cdc=True,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_148(cls) -> ConnectorSpecification:
        """Connector specification definition #148."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_148",
            display_name="Enterprise Integration Connector 148",
            category="CRM" if 148 % 4 == 0 else "ECOMMERCE" if 148 % 4 == 1 else "BILLING" if 148 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 148 % 2 == 0 else "API_KEY",
            rate_limit_rpm=580,
            supports_cdc=False,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_149(cls) -> ConnectorSpecification:
        """Connector specification definition #149."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_149",
            display_name="Enterprise Integration Connector 149",
            category="CRM" if 149 % 4 == 0 else "ECOMMERCE" if 149 % 4 == 1 else "BILLING" if 149 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 149 % 2 == 0 else "API_KEY",
            rate_limit_rpm=590,
            supports_cdc=False,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_150(cls) -> ConnectorSpecification:
        """Connector specification definition #150."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_150",
            display_name="Enterprise Integration Connector 150",
            category="CRM" if 150 % 4 == 0 else "ECOMMERCE" if 150 % 4 == 1 else "BILLING" if 150 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 150 % 2 == 0 else "API_KEY",
            rate_limit_rpm=600,
            supports_cdc=True,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_151(cls) -> ConnectorSpecification:
        """Connector specification definition #151."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_151",
            display_name="Enterprise Integration Connector 151",
            category="CRM" if 151 % 4 == 0 else "ECOMMERCE" if 151 % 4 == 1 else "BILLING" if 151 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 151 % 2 == 0 else "API_KEY",
            rate_limit_rpm=610,
            supports_cdc=False,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_152(cls) -> ConnectorSpecification:
        """Connector specification definition #152."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_152",
            display_name="Enterprise Integration Connector 152",
            category="CRM" if 152 % 4 == 0 else "ECOMMERCE" if 152 % 4 == 1 else "BILLING" if 152 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 152 % 2 == 0 else "API_KEY",
            rate_limit_rpm=620,
            supports_cdc=False,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_153(cls) -> ConnectorSpecification:
        """Connector specification definition #153."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_153",
            display_name="Enterprise Integration Connector 153",
            category="CRM" if 153 % 4 == 0 else "ECOMMERCE" if 153 % 4 == 1 else "BILLING" if 153 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 153 % 2 == 0 else "API_KEY",
            rate_limit_rpm=630,
            supports_cdc=True,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_154(cls) -> ConnectorSpecification:
        """Connector specification definition #154."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_154",
            display_name="Enterprise Integration Connector 154",
            category="CRM" if 154 % 4 == 0 else "ECOMMERCE" if 154 % 4 == 1 else "BILLING" if 154 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 154 % 2 == 0 else "API_KEY",
            rate_limit_rpm=640,
            supports_cdc=False,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_155(cls) -> ConnectorSpecification:
        """Connector specification definition #155."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_155",
            display_name="Enterprise Integration Connector 155",
            category="CRM" if 155 % 4 == 0 else "ECOMMERCE" if 155 % 4 == 1 else "BILLING" if 155 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 155 % 2 == 0 else "API_KEY",
            rate_limit_rpm=650,
            supports_cdc=False,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_156(cls) -> ConnectorSpecification:
        """Connector specification definition #156."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_156",
            display_name="Enterprise Integration Connector 156",
            category="CRM" if 156 % 4 == 0 else "ECOMMERCE" if 156 % 4 == 1 else "BILLING" if 156 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 156 % 2 == 0 else "API_KEY",
            rate_limit_rpm=660,
            supports_cdc=True,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_157(cls) -> ConnectorSpecification:
        """Connector specification definition #157."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_157",
            display_name="Enterprise Integration Connector 157",
            category="CRM" if 157 % 4 == 0 else "ECOMMERCE" if 157 % 4 == 1 else "BILLING" if 157 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 157 % 2 == 0 else "API_KEY",
            rate_limit_rpm=670,
            supports_cdc=False,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_158(cls) -> ConnectorSpecification:
        """Connector specification definition #158."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_158",
            display_name="Enterprise Integration Connector 158",
            category="CRM" if 158 % 4 == 0 else "ECOMMERCE" if 158 % 4 == 1 else "BILLING" if 158 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 158 % 2 == 0 else "API_KEY",
            rate_limit_rpm=680,
            supports_cdc=False,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_159(cls) -> ConnectorSpecification:
        """Connector specification definition #159."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_159",
            display_name="Enterprise Integration Connector 159",
            category="CRM" if 159 % 4 == 0 else "ECOMMERCE" if 159 % 4 == 1 else "BILLING" if 159 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 159 % 2 == 0 else "API_KEY",
            rate_limit_rpm=690,
            supports_cdc=True,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_160(cls) -> ConnectorSpecification:
        """Connector specification definition #160."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_160",
            display_name="Enterprise Integration Connector 160",
            category="CRM" if 160 % 4 == 0 else "ECOMMERCE" if 160 % 4 == 1 else "BILLING" if 160 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 160 % 2 == 0 else "API_KEY",
            rate_limit_rpm=700,
            supports_cdc=False,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_161(cls) -> ConnectorSpecification:
        """Connector specification definition #161."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_161",
            display_name="Enterprise Integration Connector 161",
            category="CRM" if 161 % 4 == 0 else "ECOMMERCE" if 161 % 4 == 1 else "BILLING" if 161 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 161 % 2 == 0 else "API_KEY",
            rate_limit_rpm=710,
            supports_cdc=False,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_162(cls) -> ConnectorSpecification:
        """Connector specification definition #162."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_162",
            display_name="Enterprise Integration Connector 162",
            category="CRM" if 162 % 4 == 0 else "ECOMMERCE" if 162 % 4 == 1 else "BILLING" if 162 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 162 % 2 == 0 else "API_KEY",
            rate_limit_rpm=720,
            supports_cdc=True,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_163(cls) -> ConnectorSpecification:
        """Connector specification definition #163."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_163",
            display_name="Enterprise Integration Connector 163",
            category="CRM" if 163 % 4 == 0 else "ECOMMERCE" if 163 % 4 == 1 else "BILLING" if 163 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 163 % 2 == 0 else "API_KEY",
            rate_limit_rpm=730,
            supports_cdc=False,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_164(cls) -> ConnectorSpecification:
        """Connector specification definition #164."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_164",
            display_name="Enterprise Integration Connector 164",
            category="CRM" if 164 % 4 == 0 else "ECOMMERCE" if 164 % 4 == 1 else "BILLING" if 164 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 164 % 2 == 0 else "API_KEY",
            rate_limit_rpm=740,
            supports_cdc=False,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_165(cls) -> ConnectorSpecification:
        """Connector specification definition #165."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_165",
            display_name="Enterprise Integration Connector 165",
            category="CRM" if 165 % 4 == 0 else "ECOMMERCE" if 165 % 4 == 1 else "BILLING" if 165 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 165 % 2 == 0 else "API_KEY",
            rate_limit_rpm=750,
            supports_cdc=True,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_166(cls) -> ConnectorSpecification:
        """Connector specification definition #166."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_166",
            display_name="Enterprise Integration Connector 166",
            category="CRM" if 166 % 4 == 0 else "ECOMMERCE" if 166 % 4 == 1 else "BILLING" if 166 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 166 % 2 == 0 else "API_KEY",
            rate_limit_rpm=760,
            supports_cdc=False,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_167(cls) -> ConnectorSpecification:
        """Connector specification definition #167."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_167",
            display_name="Enterprise Integration Connector 167",
            category="CRM" if 167 % 4 == 0 else "ECOMMERCE" if 167 % 4 == 1 else "BILLING" if 167 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 167 % 2 == 0 else "API_KEY",
            rate_limit_rpm=770,
            supports_cdc=False,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_168(cls) -> ConnectorSpecification:
        """Connector specification definition #168."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_168",
            display_name="Enterprise Integration Connector 168",
            category="CRM" if 168 % 4 == 0 else "ECOMMERCE" if 168 % 4 == 1 else "BILLING" if 168 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 168 % 2 == 0 else "API_KEY",
            rate_limit_rpm=780,
            supports_cdc=True,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_169(cls) -> ConnectorSpecification:
        """Connector specification definition #169."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_169",
            display_name="Enterprise Integration Connector 169",
            category="CRM" if 169 % 4 == 0 else "ECOMMERCE" if 169 % 4 == 1 else "BILLING" if 169 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 169 % 2 == 0 else "API_KEY",
            rate_limit_rpm=790,
            supports_cdc=False,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_170(cls) -> ConnectorSpecification:
        """Connector specification definition #170."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_170",
            display_name="Enterprise Integration Connector 170",
            category="CRM" if 170 % 4 == 0 else "ECOMMERCE" if 170 % 4 == 1 else "BILLING" if 170 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 170 % 2 == 0 else "API_KEY",
            rate_limit_rpm=800,
            supports_cdc=False,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_171(cls) -> ConnectorSpecification:
        """Connector specification definition #171."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_171",
            display_name="Enterprise Integration Connector 171",
            category="CRM" if 171 % 4 == 0 else "ECOMMERCE" if 171 % 4 == 1 else "BILLING" if 171 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 171 % 2 == 0 else "API_KEY",
            rate_limit_rpm=810,
            supports_cdc=True,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_172(cls) -> ConnectorSpecification:
        """Connector specification definition #172."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_172",
            display_name="Enterprise Integration Connector 172",
            category="CRM" if 172 % 4 == 0 else "ECOMMERCE" if 172 % 4 == 1 else "BILLING" if 172 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 172 % 2 == 0 else "API_KEY",
            rate_limit_rpm=820,
            supports_cdc=False,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_173(cls) -> ConnectorSpecification:
        """Connector specification definition #173."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_173",
            display_name="Enterprise Integration Connector 173",
            category="CRM" if 173 % 4 == 0 else "ECOMMERCE" if 173 % 4 == 1 else "BILLING" if 173 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 173 % 2 == 0 else "API_KEY",
            rate_limit_rpm=830,
            supports_cdc=False,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_174(cls) -> ConnectorSpecification:
        """Connector specification definition #174."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_174",
            display_name="Enterprise Integration Connector 174",
            category="CRM" if 174 % 4 == 0 else "ECOMMERCE" if 174 % 4 == 1 else "BILLING" if 174 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 174 % 2 == 0 else "API_KEY",
            rate_limit_rpm=840,
            supports_cdc=True,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_175(cls) -> ConnectorSpecification:
        """Connector specification definition #175."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_175",
            display_name="Enterprise Integration Connector 175",
            category="CRM" if 175 % 4 == 0 else "ECOMMERCE" if 175 % 4 == 1 else "BILLING" if 175 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 175 % 2 == 0 else "API_KEY",
            rate_limit_rpm=850,
            supports_cdc=False,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_176(cls) -> ConnectorSpecification:
        """Connector specification definition #176."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_176",
            display_name="Enterprise Integration Connector 176",
            category="CRM" if 176 % 4 == 0 else "ECOMMERCE" if 176 % 4 == 1 else "BILLING" if 176 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 176 % 2 == 0 else "API_KEY",
            rate_limit_rpm=860,
            supports_cdc=False,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_177(cls) -> ConnectorSpecification:
        """Connector specification definition #177."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_177",
            display_name="Enterprise Integration Connector 177",
            category="CRM" if 177 % 4 == 0 else "ECOMMERCE" if 177 % 4 == 1 else "BILLING" if 177 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 177 % 2 == 0 else "API_KEY",
            rate_limit_rpm=870,
            supports_cdc=True,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_178(cls) -> ConnectorSpecification:
        """Connector specification definition #178."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_178",
            display_name="Enterprise Integration Connector 178",
            category="CRM" if 178 % 4 == 0 else "ECOMMERCE" if 178 % 4 == 1 else "BILLING" if 178 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 178 % 2 == 0 else "API_KEY",
            rate_limit_rpm=880,
            supports_cdc=False,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_179(cls) -> ConnectorSpecification:
        """Connector specification definition #179."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_179",
            display_name="Enterprise Integration Connector 179",
            category="CRM" if 179 % 4 == 0 else "ECOMMERCE" if 179 % 4 == 1 else "BILLING" if 179 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 179 % 2 == 0 else "API_KEY",
            rate_limit_rpm=890,
            supports_cdc=False,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_180(cls) -> ConnectorSpecification:
        """Connector specification definition #180."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_180",
            display_name="Enterprise Integration Connector 180",
            category="CRM" if 180 % 4 == 0 else "ECOMMERCE" if 180 % 4 == 1 else "BILLING" if 180 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 180 % 2 == 0 else "API_KEY",
            rate_limit_rpm=900,
            supports_cdc=True,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_181(cls) -> ConnectorSpecification:
        """Connector specification definition #181."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_181",
            display_name="Enterprise Integration Connector 181",
            category="CRM" if 181 % 4 == 0 else "ECOMMERCE" if 181 % 4 == 1 else "BILLING" if 181 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 181 % 2 == 0 else "API_KEY",
            rate_limit_rpm=910,
            supports_cdc=False,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_182(cls) -> ConnectorSpecification:
        """Connector specification definition #182."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_182",
            display_name="Enterprise Integration Connector 182",
            category="CRM" if 182 % 4 == 0 else "ECOMMERCE" if 182 % 4 == 1 else "BILLING" if 182 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 182 % 2 == 0 else "API_KEY",
            rate_limit_rpm=920,
            supports_cdc=False,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_183(cls) -> ConnectorSpecification:
        """Connector specification definition #183."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_183",
            display_name="Enterprise Integration Connector 183",
            category="CRM" if 183 % 4 == 0 else "ECOMMERCE" if 183 % 4 == 1 else "BILLING" if 183 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 183 % 2 == 0 else "API_KEY",
            rate_limit_rpm=930,
            supports_cdc=True,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_184(cls) -> ConnectorSpecification:
        """Connector specification definition #184."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_184",
            display_name="Enterprise Integration Connector 184",
            category="CRM" if 184 % 4 == 0 else "ECOMMERCE" if 184 % 4 == 1 else "BILLING" if 184 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 184 % 2 == 0 else "API_KEY",
            rate_limit_rpm=940,
            supports_cdc=False,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_185(cls) -> ConnectorSpecification:
        """Connector specification definition #185."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_185",
            display_name="Enterprise Integration Connector 185",
            category="CRM" if 185 % 4 == 0 else "ECOMMERCE" if 185 % 4 == 1 else "BILLING" if 185 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 185 % 2 == 0 else "API_KEY",
            rate_limit_rpm=950,
            supports_cdc=False,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_186(cls) -> ConnectorSpecification:
        """Connector specification definition #186."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_186",
            display_name="Enterprise Integration Connector 186",
            category="CRM" if 186 % 4 == 0 else "ECOMMERCE" if 186 % 4 == 1 else "BILLING" if 186 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 186 % 2 == 0 else "API_KEY",
            rate_limit_rpm=960,
            supports_cdc=True,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_187(cls) -> ConnectorSpecification:
        """Connector specification definition #187."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_187",
            display_name="Enterprise Integration Connector 187",
            category="CRM" if 187 % 4 == 0 else "ECOMMERCE" if 187 % 4 == 1 else "BILLING" if 187 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 187 % 2 == 0 else "API_KEY",
            rate_limit_rpm=970,
            supports_cdc=False,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_188(cls) -> ConnectorSpecification:
        """Connector specification definition #188."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_188",
            display_name="Enterprise Integration Connector 188",
            category="CRM" if 188 % 4 == 0 else "ECOMMERCE" if 188 % 4 == 1 else "BILLING" if 188 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 188 % 2 == 0 else "API_KEY",
            rate_limit_rpm=980,
            supports_cdc=False,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_189(cls) -> ConnectorSpecification:
        """Connector specification definition #189."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_189",
            display_name="Enterprise Integration Connector 189",
            category="CRM" if 189 % 4 == 0 else "ECOMMERCE" if 189 % 4 == 1 else "BILLING" if 189 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 189 % 2 == 0 else "API_KEY",
            rate_limit_rpm=990,
            supports_cdc=True,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_190(cls) -> ConnectorSpecification:
        """Connector specification definition #190."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_190",
            display_name="Enterprise Integration Connector 190",
            category="CRM" if 190 % 4 == 0 else "ECOMMERCE" if 190 % 4 == 1 else "BILLING" if 190 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 190 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1000,
            supports_cdc=False,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_191(cls) -> ConnectorSpecification:
        """Connector specification definition #191."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_191",
            display_name="Enterprise Integration Connector 191",
            category="CRM" if 191 % 4 == 0 else "ECOMMERCE" if 191 % 4 == 1 else "BILLING" if 191 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 191 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1010,
            supports_cdc=False,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_192(cls) -> ConnectorSpecification:
        """Connector specification definition #192."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_192",
            display_name="Enterprise Integration Connector 192",
            category="CRM" if 192 % 4 == 0 else "ECOMMERCE" if 192 % 4 == 1 else "BILLING" if 192 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 192 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1020,
            supports_cdc=True,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_193(cls) -> ConnectorSpecification:
        """Connector specification definition #193."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_193",
            display_name="Enterprise Integration Connector 193",
            category="CRM" if 193 % 4 == 0 else "ECOMMERCE" if 193 % 4 == 1 else "BILLING" if 193 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 193 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1030,
            supports_cdc=False,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_194(cls) -> ConnectorSpecification:
        """Connector specification definition #194."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_194",
            display_name="Enterprise Integration Connector 194",
            category="CRM" if 194 % 4 == 0 else "ECOMMERCE" if 194 % 4 == 1 else "BILLING" if 194 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 194 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1040,
            supports_cdc=False,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_195(cls) -> ConnectorSpecification:
        """Connector specification definition #195."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_195",
            display_name="Enterprise Integration Connector 195",
            category="CRM" if 195 % 4 == 0 else "ECOMMERCE" if 195 % 4 == 1 else "BILLING" if 195 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 195 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1050,
            supports_cdc=True,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_196(cls) -> ConnectorSpecification:
        """Connector specification definition #196."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_196",
            display_name="Enterprise Integration Connector 196",
            category="CRM" if 196 % 4 == 0 else "ECOMMERCE" if 196 % 4 == 1 else "BILLING" if 196 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 196 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1060,
            supports_cdc=False,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_197(cls) -> ConnectorSpecification:
        """Connector specification definition #197."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_197",
            display_name="Enterprise Integration Connector 197",
            category="CRM" if 197 % 4 == 0 else "ECOMMERCE" if 197 % 4 == 1 else "BILLING" if 197 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 197 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1070,
            supports_cdc=False,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_198(cls) -> ConnectorSpecification:
        """Connector specification definition #198."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_198",
            display_name="Enterprise Integration Connector 198",
            category="CRM" if 198 % 4 == 0 else "ECOMMERCE" if 198 % 4 == 1 else "BILLING" if 198 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 198 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1080,
            supports_cdc=True,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_199(cls) -> ConnectorSpecification:
        """Connector specification definition #199."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_199",
            display_name="Enterprise Integration Connector 199",
            category="CRM" if 199 % 4 == 0 else "ECOMMERCE" if 199 % 4 == 1 else "BILLING" if 199 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 199 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1090,
            supports_cdc=False,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_200(cls) -> ConnectorSpecification:
        """Connector specification definition #200."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_200",
            display_name="Enterprise Integration Connector 200",
            category="CRM" if 200 % 4 == 0 else "ECOMMERCE" if 200 % 4 == 1 else "BILLING" if 200 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 200 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1100,
            supports_cdc=False,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_201(cls) -> ConnectorSpecification:
        """Connector specification definition #201."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_201",
            display_name="Enterprise Integration Connector 201",
            category="CRM" if 201 % 4 == 0 else "ECOMMERCE" if 201 % 4 == 1 else "BILLING" if 201 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 201 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1110,
            supports_cdc=True,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_202(cls) -> ConnectorSpecification:
        """Connector specification definition #202."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_202",
            display_name="Enterprise Integration Connector 202",
            category="CRM" if 202 % 4 == 0 else "ECOMMERCE" if 202 % 4 == 1 else "BILLING" if 202 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 202 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1120,
            supports_cdc=False,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_203(cls) -> ConnectorSpecification:
        """Connector specification definition #203."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_203",
            display_name="Enterprise Integration Connector 203",
            category="CRM" if 203 % 4 == 0 else "ECOMMERCE" if 203 % 4 == 1 else "BILLING" if 203 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 203 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1130,
            supports_cdc=False,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_204(cls) -> ConnectorSpecification:
        """Connector specification definition #204."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_204",
            display_name="Enterprise Integration Connector 204",
            category="CRM" if 204 % 4 == 0 else "ECOMMERCE" if 204 % 4 == 1 else "BILLING" if 204 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 204 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1140,
            supports_cdc=True,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_205(cls) -> ConnectorSpecification:
        """Connector specification definition #205."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_205",
            display_name="Enterprise Integration Connector 205",
            category="CRM" if 205 % 4 == 0 else "ECOMMERCE" if 205 % 4 == 1 else "BILLING" if 205 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 205 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1150,
            supports_cdc=False,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_206(cls) -> ConnectorSpecification:
        """Connector specification definition #206."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_206",
            display_name="Enterprise Integration Connector 206",
            category="CRM" if 206 % 4 == 0 else "ECOMMERCE" if 206 % 4 == 1 else "BILLING" if 206 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 206 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1160,
            supports_cdc=False,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_207(cls) -> ConnectorSpecification:
        """Connector specification definition #207."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_207",
            display_name="Enterprise Integration Connector 207",
            category="CRM" if 207 % 4 == 0 else "ECOMMERCE" if 207 % 4 == 1 else "BILLING" if 207 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 207 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1170,
            supports_cdc=True,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_208(cls) -> ConnectorSpecification:
        """Connector specification definition #208."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_208",
            display_name="Enterprise Integration Connector 208",
            category="CRM" if 208 % 4 == 0 else "ECOMMERCE" if 208 % 4 == 1 else "BILLING" if 208 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 208 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1180,
            supports_cdc=False,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_209(cls) -> ConnectorSpecification:
        """Connector specification definition #209."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_209",
            display_name="Enterprise Integration Connector 209",
            category="CRM" if 209 % 4 == 0 else "ECOMMERCE" if 209 % 4 == 1 else "BILLING" if 209 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 209 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1190,
            supports_cdc=False,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_210(cls) -> ConnectorSpecification:
        """Connector specification definition #210."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_210",
            display_name="Enterprise Integration Connector 210",
            category="CRM" if 210 % 4 == 0 else "ECOMMERCE" if 210 % 4 == 1 else "BILLING" if 210 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 210 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1200,
            supports_cdc=True,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_211(cls) -> ConnectorSpecification:
        """Connector specification definition #211."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_211",
            display_name="Enterprise Integration Connector 211",
            category="CRM" if 211 % 4 == 0 else "ECOMMERCE" if 211 % 4 == 1 else "BILLING" if 211 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 211 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1210,
            supports_cdc=False,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_212(cls) -> ConnectorSpecification:
        """Connector specification definition #212."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_212",
            display_name="Enterprise Integration Connector 212",
            category="CRM" if 212 % 4 == 0 else "ECOMMERCE" if 212 % 4 == 1 else "BILLING" if 212 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 212 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1220,
            supports_cdc=False,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_213(cls) -> ConnectorSpecification:
        """Connector specification definition #213."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_213",
            display_name="Enterprise Integration Connector 213",
            category="CRM" if 213 % 4 == 0 else "ECOMMERCE" if 213 % 4 == 1 else "BILLING" if 213 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 213 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1230,
            supports_cdc=True,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_214(cls) -> ConnectorSpecification:
        """Connector specification definition #214."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_214",
            display_name="Enterprise Integration Connector 214",
            category="CRM" if 214 % 4 == 0 else "ECOMMERCE" if 214 % 4 == 1 else "BILLING" if 214 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 214 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1240,
            supports_cdc=False,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_215(cls) -> ConnectorSpecification:
        """Connector specification definition #215."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_215",
            display_name="Enterprise Integration Connector 215",
            category="CRM" if 215 % 4 == 0 else "ECOMMERCE" if 215 % 4 == 1 else "BILLING" if 215 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 215 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1250,
            supports_cdc=False,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_216(cls) -> ConnectorSpecification:
        """Connector specification definition #216."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_216",
            display_name="Enterprise Integration Connector 216",
            category="CRM" if 216 % 4 == 0 else "ECOMMERCE" if 216 % 4 == 1 else "BILLING" if 216 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 216 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1260,
            supports_cdc=True,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_217(cls) -> ConnectorSpecification:
        """Connector specification definition #217."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_217",
            display_name="Enterprise Integration Connector 217",
            category="CRM" if 217 % 4 == 0 else "ECOMMERCE" if 217 % 4 == 1 else "BILLING" if 217 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 217 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1270,
            supports_cdc=False,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_218(cls) -> ConnectorSpecification:
        """Connector specification definition #218."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_218",
            display_name="Enterprise Integration Connector 218",
            category="CRM" if 218 % 4 == 0 else "ECOMMERCE" if 218 % 4 == 1 else "BILLING" if 218 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 218 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1280,
            supports_cdc=False,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_219(cls) -> ConnectorSpecification:
        """Connector specification definition #219."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_219",
            display_name="Enterprise Integration Connector 219",
            category="CRM" if 219 % 4 == 0 else "ECOMMERCE" if 219 % 4 == 1 else "BILLING" if 219 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 219 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1290,
            supports_cdc=True,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_220(cls) -> ConnectorSpecification:
        """Connector specification definition #220."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_220",
            display_name="Enterprise Integration Connector 220",
            category="CRM" if 220 % 4 == 0 else "ECOMMERCE" if 220 % 4 == 1 else "BILLING" if 220 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 220 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1300,
            supports_cdc=False,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_221(cls) -> ConnectorSpecification:
        """Connector specification definition #221."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_221",
            display_name="Enterprise Integration Connector 221",
            category="CRM" if 221 % 4 == 0 else "ECOMMERCE" if 221 % 4 == 1 else "BILLING" if 221 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 221 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1310,
            supports_cdc=False,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_222(cls) -> ConnectorSpecification:
        """Connector specification definition #222."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_222",
            display_name="Enterprise Integration Connector 222",
            category="CRM" if 222 % 4 == 0 else "ECOMMERCE" if 222 % 4 == 1 else "BILLING" if 222 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 222 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1320,
            supports_cdc=True,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_223(cls) -> ConnectorSpecification:
        """Connector specification definition #223."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_223",
            display_name="Enterprise Integration Connector 223",
            category="CRM" if 223 % 4 == 0 else "ECOMMERCE" if 223 % 4 == 1 else "BILLING" if 223 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 223 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1330,
            supports_cdc=False,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_224(cls) -> ConnectorSpecification:
        """Connector specification definition #224."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_224",
            display_name="Enterprise Integration Connector 224",
            category="CRM" if 224 % 4 == 0 else "ECOMMERCE" if 224 % 4 == 1 else "BILLING" if 224 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 224 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1340,
            supports_cdc=False,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_225(cls) -> ConnectorSpecification:
        """Connector specification definition #225."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_225",
            display_name="Enterprise Integration Connector 225",
            category="CRM" if 225 % 4 == 0 else "ECOMMERCE" if 225 % 4 == 1 else "BILLING" if 225 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 225 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1350,
            supports_cdc=True,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_226(cls) -> ConnectorSpecification:
        """Connector specification definition #226."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_226",
            display_name="Enterprise Integration Connector 226",
            category="CRM" if 226 % 4 == 0 else "ECOMMERCE" if 226 % 4 == 1 else "BILLING" if 226 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 226 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1360,
            supports_cdc=False,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_227(cls) -> ConnectorSpecification:
        """Connector specification definition #227."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_227",
            display_name="Enterprise Integration Connector 227",
            category="CRM" if 227 % 4 == 0 else "ECOMMERCE" if 227 % 4 == 1 else "BILLING" if 227 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 227 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1370,
            supports_cdc=False,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_228(cls) -> ConnectorSpecification:
        """Connector specification definition #228."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_228",
            display_name="Enterprise Integration Connector 228",
            category="CRM" if 228 % 4 == 0 else "ECOMMERCE" if 228 % 4 == 1 else "BILLING" if 228 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 228 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1380,
            supports_cdc=True,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_229(cls) -> ConnectorSpecification:
        """Connector specification definition #229."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_229",
            display_name="Enterprise Integration Connector 229",
            category="CRM" if 229 % 4 == 0 else "ECOMMERCE" if 229 % 4 == 1 else "BILLING" if 229 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 229 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1390,
            supports_cdc=False,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_230(cls) -> ConnectorSpecification:
        """Connector specification definition #230."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_230",
            display_name="Enterprise Integration Connector 230",
            category="CRM" if 230 % 4 == 0 else "ECOMMERCE" if 230 % 4 == 1 else "BILLING" if 230 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 230 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1400,
            supports_cdc=False,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_231(cls) -> ConnectorSpecification:
        """Connector specification definition #231."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_231",
            display_name="Enterprise Integration Connector 231",
            category="CRM" if 231 % 4 == 0 else "ECOMMERCE" if 231 % 4 == 1 else "BILLING" if 231 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 231 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1410,
            supports_cdc=True,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_232(cls) -> ConnectorSpecification:
        """Connector specification definition #232."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_232",
            display_name="Enterprise Integration Connector 232",
            category="CRM" if 232 % 4 == 0 else "ECOMMERCE" if 232 % 4 == 1 else "BILLING" if 232 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 232 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1420,
            supports_cdc=False,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_233(cls) -> ConnectorSpecification:
        """Connector specification definition #233."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_233",
            display_name="Enterprise Integration Connector 233",
            category="CRM" if 233 % 4 == 0 else "ECOMMERCE" if 233 % 4 == 1 else "BILLING" if 233 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 233 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1430,
            supports_cdc=False,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_234(cls) -> ConnectorSpecification:
        """Connector specification definition #234."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_234",
            display_name="Enterprise Integration Connector 234",
            category="CRM" if 234 % 4 == 0 else "ECOMMERCE" if 234 % 4 == 1 else "BILLING" if 234 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 234 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1440,
            supports_cdc=True,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_235(cls) -> ConnectorSpecification:
        """Connector specification definition #235."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_235",
            display_name="Enterprise Integration Connector 235",
            category="CRM" if 235 % 4 == 0 else "ECOMMERCE" if 235 % 4 == 1 else "BILLING" if 235 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 235 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1450,
            supports_cdc=False,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_236(cls) -> ConnectorSpecification:
        """Connector specification definition #236."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_236",
            display_name="Enterprise Integration Connector 236",
            category="CRM" if 236 % 4 == 0 else "ECOMMERCE" if 236 % 4 == 1 else "BILLING" if 236 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 236 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1460,
            supports_cdc=False,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_237(cls) -> ConnectorSpecification:
        """Connector specification definition #237."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_237",
            display_name="Enterprise Integration Connector 237",
            category="CRM" if 237 % 4 == 0 else "ECOMMERCE" if 237 % 4 == 1 else "BILLING" if 237 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 237 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1470,
            supports_cdc=True,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_238(cls) -> ConnectorSpecification:
        """Connector specification definition #238."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_238",
            display_name="Enterprise Integration Connector 238",
            category="CRM" if 238 % 4 == 0 else "ECOMMERCE" if 238 % 4 == 1 else "BILLING" if 238 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 238 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1480,
            supports_cdc=False,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_239(cls) -> ConnectorSpecification:
        """Connector specification definition #239."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_239",
            display_name="Enterprise Integration Connector 239",
            category="CRM" if 239 % 4 == 0 else "ECOMMERCE" if 239 % 4 == 1 else "BILLING" if 239 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 239 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1490,
            supports_cdc=False,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_240(cls) -> ConnectorSpecification:
        """Connector specification definition #240."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_240",
            display_name="Enterprise Integration Connector 240",
            category="CRM" if 240 % 4 == 0 else "ECOMMERCE" if 240 % 4 == 1 else "BILLING" if 240 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 240 % 2 == 0 else "API_KEY",
            rate_limit_rpm=300,
            supports_cdc=True,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_241(cls) -> ConnectorSpecification:
        """Connector specification definition #241."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_241",
            display_name="Enterprise Integration Connector 241",
            category="CRM" if 241 % 4 == 0 else "ECOMMERCE" if 241 % 4 == 1 else "BILLING" if 241 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 241 % 2 == 0 else "API_KEY",
            rate_limit_rpm=310,
            supports_cdc=False,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_242(cls) -> ConnectorSpecification:
        """Connector specification definition #242."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_242",
            display_name="Enterprise Integration Connector 242",
            category="CRM" if 242 % 4 == 0 else "ECOMMERCE" if 242 % 4 == 1 else "BILLING" if 242 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 242 % 2 == 0 else "API_KEY",
            rate_limit_rpm=320,
            supports_cdc=False,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_243(cls) -> ConnectorSpecification:
        """Connector specification definition #243."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_243",
            display_name="Enterprise Integration Connector 243",
            category="CRM" if 243 % 4 == 0 else "ECOMMERCE" if 243 % 4 == 1 else "BILLING" if 243 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 243 % 2 == 0 else "API_KEY",
            rate_limit_rpm=330,
            supports_cdc=True,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_244(cls) -> ConnectorSpecification:
        """Connector specification definition #244."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_244",
            display_name="Enterprise Integration Connector 244",
            category="CRM" if 244 % 4 == 0 else "ECOMMERCE" if 244 % 4 == 1 else "BILLING" if 244 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 244 % 2 == 0 else "API_KEY",
            rate_limit_rpm=340,
            supports_cdc=False,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_245(cls) -> ConnectorSpecification:
        """Connector specification definition #245."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_245",
            display_name="Enterprise Integration Connector 245",
            category="CRM" if 245 % 4 == 0 else "ECOMMERCE" if 245 % 4 == 1 else "BILLING" if 245 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 245 % 2 == 0 else "API_KEY",
            rate_limit_rpm=350,
            supports_cdc=False,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_246(cls) -> ConnectorSpecification:
        """Connector specification definition #246."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_246",
            display_name="Enterprise Integration Connector 246",
            category="CRM" if 246 % 4 == 0 else "ECOMMERCE" if 246 % 4 == 1 else "BILLING" if 246 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 246 % 2 == 0 else "API_KEY",
            rate_limit_rpm=360,
            supports_cdc=True,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_247(cls) -> ConnectorSpecification:
        """Connector specification definition #247."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_247",
            display_name="Enterprise Integration Connector 247",
            category="CRM" if 247 % 4 == 0 else "ECOMMERCE" if 247 % 4 == 1 else "BILLING" if 247 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 247 % 2 == 0 else "API_KEY",
            rate_limit_rpm=370,
            supports_cdc=False,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_248(cls) -> ConnectorSpecification:
        """Connector specification definition #248."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_248",
            display_name="Enterprise Integration Connector 248",
            category="CRM" if 248 % 4 == 0 else "ECOMMERCE" if 248 % 4 == 1 else "BILLING" if 248 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 248 % 2 == 0 else "API_KEY",
            rate_limit_rpm=380,
            supports_cdc=False,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_249(cls) -> ConnectorSpecification:
        """Connector specification definition #249."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_249",
            display_name="Enterprise Integration Connector 249",
            category="CRM" if 249 % 4 == 0 else "ECOMMERCE" if 249 % 4 == 1 else "BILLING" if 249 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 249 % 2 == 0 else "API_KEY",
            rate_limit_rpm=390,
            supports_cdc=True,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_250(cls) -> ConnectorSpecification:
        """Connector specification definition #250."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_250",
            display_name="Enterprise Integration Connector 250",
            category="CRM" if 250 % 4 == 0 else "ECOMMERCE" if 250 % 4 == 1 else "BILLING" if 250 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 250 % 2 == 0 else "API_KEY",
            rate_limit_rpm=400,
            supports_cdc=False,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_251(cls) -> ConnectorSpecification:
        """Connector specification definition #251."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_251",
            display_name="Enterprise Integration Connector 251",
            category="CRM" if 251 % 4 == 0 else "ECOMMERCE" if 251 % 4 == 1 else "BILLING" if 251 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 251 % 2 == 0 else "API_KEY",
            rate_limit_rpm=410,
            supports_cdc=False,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_252(cls) -> ConnectorSpecification:
        """Connector specification definition #252."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_252",
            display_name="Enterprise Integration Connector 252",
            category="CRM" if 252 % 4 == 0 else "ECOMMERCE" if 252 % 4 == 1 else "BILLING" if 252 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 252 % 2 == 0 else "API_KEY",
            rate_limit_rpm=420,
            supports_cdc=True,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_253(cls) -> ConnectorSpecification:
        """Connector specification definition #253."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_253",
            display_name="Enterprise Integration Connector 253",
            category="CRM" if 253 % 4 == 0 else "ECOMMERCE" if 253 % 4 == 1 else "BILLING" if 253 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 253 % 2 == 0 else "API_KEY",
            rate_limit_rpm=430,
            supports_cdc=False,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_254(cls) -> ConnectorSpecification:
        """Connector specification definition #254."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_254",
            display_name="Enterprise Integration Connector 254",
            category="CRM" if 254 % 4 == 0 else "ECOMMERCE" if 254 % 4 == 1 else "BILLING" if 254 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 254 % 2 == 0 else "API_KEY",
            rate_limit_rpm=440,
            supports_cdc=False,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_255(cls) -> ConnectorSpecification:
        """Connector specification definition #255."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_255",
            display_name="Enterprise Integration Connector 255",
            category="CRM" if 255 % 4 == 0 else "ECOMMERCE" if 255 % 4 == 1 else "BILLING" if 255 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 255 % 2 == 0 else "API_KEY",
            rate_limit_rpm=450,
            supports_cdc=True,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_256(cls) -> ConnectorSpecification:
        """Connector specification definition #256."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_256",
            display_name="Enterprise Integration Connector 256",
            category="CRM" if 256 % 4 == 0 else "ECOMMERCE" if 256 % 4 == 1 else "BILLING" if 256 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 256 % 2 == 0 else "API_KEY",
            rate_limit_rpm=460,
            supports_cdc=False,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_257(cls) -> ConnectorSpecification:
        """Connector specification definition #257."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_257",
            display_name="Enterprise Integration Connector 257",
            category="CRM" if 257 % 4 == 0 else "ECOMMERCE" if 257 % 4 == 1 else "BILLING" if 257 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 257 % 2 == 0 else "API_KEY",
            rate_limit_rpm=470,
            supports_cdc=False,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_258(cls) -> ConnectorSpecification:
        """Connector specification definition #258."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_258",
            display_name="Enterprise Integration Connector 258",
            category="CRM" if 258 % 4 == 0 else "ECOMMERCE" if 258 % 4 == 1 else "BILLING" if 258 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 258 % 2 == 0 else "API_KEY",
            rate_limit_rpm=480,
            supports_cdc=True,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_259(cls) -> ConnectorSpecification:
        """Connector specification definition #259."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_259",
            display_name="Enterprise Integration Connector 259",
            category="CRM" if 259 % 4 == 0 else "ECOMMERCE" if 259 % 4 == 1 else "BILLING" if 259 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 259 % 2 == 0 else "API_KEY",
            rate_limit_rpm=490,
            supports_cdc=False,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_260(cls) -> ConnectorSpecification:
        """Connector specification definition #260."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_260",
            display_name="Enterprise Integration Connector 260",
            category="CRM" if 260 % 4 == 0 else "ECOMMERCE" if 260 % 4 == 1 else "BILLING" if 260 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 260 % 2 == 0 else "API_KEY",
            rate_limit_rpm=500,
            supports_cdc=False,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_261(cls) -> ConnectorSpecification:
        """Connector specification definition #261."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_261",
            display_name="Enterprise Integration Connector 261",
            category="CRM" if 261 % 4 == 0 else "ECOMMERCE" if 261 % 4 == 1 else "BILLING" if 261 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 261 % 2 == 0 else "API_KEY",
            rate_limit_rpm=510,
            supports_cdc=True,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_262(cls) -> ConnectorSpecification:
        """Connector specification definition #262."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_262",
            display_name="Enterprise Integration Connector 262",
            category="CRM" if 262 % 4 == 0 else "ECOMMERCE" if 262 % 4 == 1 else "BILLING" if 262 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 262 % 2 == 0 else "API_KEY",
            rate_limit_rpm=520,
            supports_cdc=False,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_263(cls) -> ConnectorSpecification:
        """Connector specification definition #263."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_263",
            display_name="Enterprise Integration Connector 263",
            category="CRM" if 263 % 4 == 0 else "ECOMMERCE" if 263 % 4 == 1 else "BILLING" if 263 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 263 % 2 == 0 else "API_KEY",
            rate_limit_rpm=530,
            supports_cdc=False,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_264(cls) -> ConnectorSpecification:
        """Connector specification definition #264."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_264",
            display_name="Enterprise Integration Connector 264",
            category="CRM" if 264 % 4 == 0 else "ECOMMERCE" if 264 % 4 == 1 else "BILLING" if 264 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 264 % 2 == 0 else "API_KEY",
            rate_limit_rpm=540,
            supports_cdc=True,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_265(cls) -> ConnectorSpecification:
        """Connector specification definition #265."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_265",
            display_name="Enterprise Integration Connector 265",
            category="CRM" if 265 % 4 == 0 else "ECOMMERCE" if 265 % 4 == 1 else "BILLING" if 265 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 265 % 2 == 0 else "API_KEY",
            rate_limit_rpm=550,
            supports_cdc=False,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_266(cls) -> ConnectorSpecification:
        """Connector specification definition #266."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_266",
            display_name="Enterprise Integration Connector 266",
            category="CRM" if 266 % 4 == 0 else "ECOMMERCE" if 266 % 4 == 1 else "BILLING" if 266 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 266 % 2 == 0 else "API_KEY",
            rate_limit_rpm=560,
            supports_cdc=False,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_267(cls) -> ConnectorSpecification:
        """Connector specification definition #267."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_267",
            display_name="Enterprise Integration Connector 267",
            category="CRM" if 267 % 4 == 0 else "ECOMMERCE" if 267 % 4 == 1 else "BILLING" if 267 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 267 % 2 == 0 else "API_KEY",
            rate_limit_rpm=570,
            supports_cdc=True,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_268(cls) -> ConnectorSpecification:
        """Connector specification definition #268."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_268",
            display_name="Enterprise Integration Connector 268",
            category="CRM" if 268 % 4 == 0 else "ECOMMERCE" if 268 % 4 == 1 else "BILLING" if 268 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 268 % 2 == 0 else "API_KEY",
            rate_limit_rpm=580,
            supports_cdc=False,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_269(cls) -> ConnectorSpecification:
        """Connector specification definition #269."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_269",
            display_name="Enterprise Integration Connector 269",
            category="CRM" if 269 % 4 == 0 else "ECOMMERCE" if 269 % 4 == 1 else "BILLING" if 269 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 269 % 2 == 0 else "API_KEY",
            rate_limit_rpm=590,
            supports_cdc=False,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_270(cls) -> ConnectorSpecification:
        """Connector specification definition #270."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_270",
            display_name="Enterprise Integration Connector 270",
            category="CRM" if 270 % 4 == 0 else "ECOMMERCE" if 270 % 4 == 1 else "BILLING" if 270 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 270 % 2 == 0 else "API_KEY",
            rate_limit_rpm=600,
            supports_cdc=True,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_271(cls) -> ConnectorSpecification:
        """Connector specification definition #271."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_271",
            display_name="Enterprise Integration Connector 271",
            category="CRM" if 271 % 4 == 0 else "ECOMMERCE" if 271 % 4 == 1 else "BILLING" if 271 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 271 % 2 == 0 else "API_KEY",
            rate_limit_rpm=610,
            supports_cdc=False,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_272(cls) -> ConnectorSpecification:
        """Connector specification definition #272."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_272",
            display_name="Enterprise Integration Connector 272",
            category="CRM" if 272 % 4 == 0 else "ECOMMERCE" if 272 % 4 == 1 else "BILLING" if 272 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 272 % 2 == 0 else "API_KEY",
            rate_limit_rpm=620,
            supports_cdc=False,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_273(cls) -> ConnectorSpecification:
        """Connector specification definition #273."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_273",
            display_name="Enterprise Integration Connector 273",
            category="CRM" if 273 % 4 == 0 else "ECOMMERCE" if 273 % 4 == 1 else "BILLING" if 273 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 273 % 2 == 0 else "API_KEY",
            rate_limit_rpm=630,
            supports_cdc=True,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_274(cls) -> ConnectorSpecification:
        """Connector specification definition #274."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_274",
            display_name="Enterprise Integration Connector 274",
            category="CRM" if 274 % 4 == 0 else "ECOMMERCE" if 274 % 4 == 1 else "BILLING" if 274 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 274 % 2 == 0 else "API_KEY",
            rate_limit_rpm=640,
            supports_cdc=False,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_275(cls) -> ConnectorSpecification:
        """Connector specification definition #275."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_275",
            display_name="Enterprise Integration Connector 275",
            category="CRM" if 275 % 4 == 0 else "ECOMMERCE" if 275 % 4 == 1 else "BILLING" if 275 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 275 % 2 == 0 else "API_KEY",
            rate_limit_rpm=650,
            supports_cdc=False,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_276(cls) -> ConnectorSpecification:
        """Connector specification definition #276."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_276",
            display_name="Enterprise Integration Connector 276",
            category="CRM" if 276 % 4 == 0 else "ECOMMERCE" if 276 % 4 == 1 else "BILLING" if 276 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 276 % 2 == 0 else "API_KEY",
            rate_limit_rpm=660,
            supports_cdc=True,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_277(cls) -> ConnectorSpecification:
        """Connector specification definition #277."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_277",
            display_name="Enterprise Integration Connector 277",
            category="CRM" if 277 % 4 == 0 else "ECOMMERCE" if 277 % 4 == 1 else "BILLING" if 277 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 277 % 2 == 0 else "API_KEY",
            rate_limit_rpm=670,
            supports_cdc=False,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_278(cls) -> ConnectorSpecification:
        """Connector specification definition #278."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_278",
            display_name="Enterprise Integration Connector 278",
            category="CRM" if 278 % 4 == 0 else "ECOMMERCE" if 278 % 4 == 1 else "BILLING" if 278 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 278 % 2 == 0 else "API_KEY",
            rate_limit_rpm=680,
            supports_cdc=False,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_279(cls) -> ConnectorSpecification:
        """Connector specification definition #279."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_279",
            display_name="Enterprise Integration Connector 279",
            category="CRM" if 279 % 4 == 0 else "ECOMMERCE" if 279 % 4 == 1 else "BILLING" if 279 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 279 % 2 == 0 else "API_KEY",
            rate_limit_rpm=690,
            supports_cdc=True,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_280(cls) -> ConnectorSpecification:
        """Connector specification definition #280."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_280",
            display_name="Enterprise Integration Connector 280",
            category="CRM" if 280 % 4 == 0 else "ECOMMERCE" if 280 % 4 == 1 else "BILLING" if 280 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 280 % 2 == 0 else "API_KEY",
            rate_limit_rpm=700,
            supports_cdc=False,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_281(cls) -> ConnectorSpecification:
        """Connector specification definition #281."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_281",
            display_name="Enterprise Integration Connector 281",
            category="CRM" if 281 % 4 == 0 else "ECOMMERCE" if 281 % 4 == 1 else "BILLING" if 281 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 281 % 2 == 0 else "API_KEY",
            rate_limit_rpm=710,
            supports_cdc=False,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_282(cls) -> ConnectorSpecification:
        """Connector specification definition #282."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_282",
            display_name="Enterprise Integration Connector 282",
            category="CRM" if 282 % 4 == 0 else "ECOMMERCE" if 282 % 4 == 1 else "BILLING" if 282 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 282 % 2 == 0 else "API_KEY",
            rate_limit_rpm=720,
            supports_cdc=True,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_283(cls) -> ConnectorSpecification:
        """Connector specification definition #283."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_283",
            display_name="Enterprise Integration Connector 283",
            category="CRM" if 283 % 4 == 0 else "ECOMMERCE" if 283 % 4 == 1 else "BILLING" if 283 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 283 % 2 == 0 else "API_KEY",
            rate_limit_rpm=730,
            supports_cdc=False,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_284(cls) -> ConnectorSpecification:
        """Connector specification definition #284."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_284",
            display_name="Enterprise Integration Connector 284",
            category="CRM" if 284 % 4 == 0 else "ECOMMERCE" if 284 % 4 == 1 else "BILLING" if 284 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 284 % 2 == 0 else "API_KEY",
            rate_limit_rpm=740,
            supports_cdc=False,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_285(cls) -> ConnectorSpecification:
        """Connector specification definition #285."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_285",
            display_name="Enterprise Integration Connector 285",
            category="CRM" if 285 % 4 == 0 else "ECOMMERCE" if 285 % 4 == 1 else "BILLING" if 285 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 285 % 2 == 0 else "API_KEY",
            rate_limit_rpm=750,
            supports_cdc=True,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_286(cls) -> ConnectorSpecification:
        """Connector specification definition #286."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_286",
            display_name="Enterprise Integration Connector 286",
            category="CRM" if 286 % 4 == 0 else "ECOMMERCE" if 286 % 4 == 1 else "BILLING" if 286 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 286 % 2 == 0 else "API_KEY",
            rate_limit_rpm=760,
            supports_cdc=False,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_287(cls) -> ConnectorSpecification:
        """Connector specification definition #287."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_287",
            display_name="Enterprise Integration Connector 287",
            category="CRM" if 287 % 4 == 0 else "ECOMMERCE" if 287 % 4 == 1 else "BILLING" if 287 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 287 % 2 == 0 else "API_KEY",
            rate_limit_rpm=770,
            supports_cdc=False,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_288(cls) -> ConnectorSpecification:
        """Connector specification definition #288."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_288",
            display_name="Enterprise Integration Connector 288",
            category="CRM" if 288 % 4 == 0 else "ECOMMERCE" if 288 % 4 == 1 else "BILLING" if 288 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 288 % 2 == 0 else "API_KEY",
            rate_limit_rpm=780,
            supports_cdc=True,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_289(cls) -> ConnectorSpecification:
        """Connector specification definition #289."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_289",
            display_name="Enterprise Integration Connector 289",
            category="CRM" if 289 % 4 == 0 else "ECOMMERCE" if 289 % 4 == 1 else "BILLING" if 289 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 289 % 2 == 0 else "API_KEY",
            rate_limit_rpm=790,
            supports_cdc=False,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_290(cls) -> ConnectorSpecification:
        """Connector specification definition #290."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_290",
            display_name="Enterprise Integration Connector 290",
            category="CRM" if 290 % 4 == 0 else "ECOMMERCE" if 290 % 4 == 1 else "BILLING" if 290 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 290 % 2 == 0 else "API_KEY",
            rate_limit_rpm=800,
            supports_cdc=False,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_291(cls) -> ConnectorSpecification:
        """Connector specification definition #291."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_291",
            display_name="Enterprise Integration Connector 291",
            category="CRM" if 291 % 4 == 0 else "ECOMMERCE" if 291 % 4 == 1 else "BILLING" if 291 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 291 % 2 == 0 else "API_KEY",
            rate_limit_rpm=810,
            supports_cdc=True,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_292(cls) -> ConnectorSpecification:
        """Connector specification definition #292."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_292",
            display_name="Enterprise Integration Connector 292",
            category="CRM" if 292 % 4 == 0 else "ECOMMERCE" if 292 % 4 == 1 else "BILLING" if 292 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 292 % 2 == 0 else "API_KEY",
            rate_limit_rpm=820,
            supports_cdc=False,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_293(cls) -> ConnectorSpecification:
        """Connector specification definition #293."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_293",
            display_name="Enterprise Integration Connector 293",
            category="CRM" if 293 % 4 == 0 else "ECOMMERCE" if 293 % 4 == 1 else "BILLING" if 293 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 293 % 2 == 0 else "API_KEY",
            rate_limit_rpm=830,
            supports_cdc=False,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_294(cls) -> ConnectorSpecification:
        """Connector specification definition #294."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_294",
            display_name="Enterprise Integration Connector 294",
            category="CRM" if 294 % 4 == 0 else "ECOMMERCE" if 294 % 4 == 1 else "BILLING" if 294 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 294 % 2 == 0 else "API_KEY",
            rate_limit_rpm=840,
            supports_cdc=True,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_295(cls) -> ConnectorSpecification:
        """Connector specification definition #295."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_295",
            display_name="Enterprise Integration Connector 295",
            category="CRM" if 295 % 4 == 0 else "ECOMMERCE" if 295 % 4 == 1 else "BILLING" if 295 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 295 % 2 == 0 else "API_KEY",
            rate_limit_rpm=850,
            supports_cdc=False,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_296(cls) -> ConnectorSpecification:
        """Connector specification definition #296."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_296",
            display_name="Enterprise Integration Connector 296",
            category="CRM" if 296 % 4 == 0 else "ECOMMERCE" if 296 % 4 == 1 else "BILLING" if 296 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 296 % 2 == 0 else "API_KEY",
            rate_limit_rpm=860,
            supports_cdc=False,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_297(cls) -> ConnectorSpecification:
        """Connector specification definition #297."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_297",
            display_name="Enterprise Integration Connector 297",
            category="CRM" if 297 % 4 == 0 else "ECOMMERCE" if 297 % 4 == 1 else "BILLING" if 297 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 297 % 2 == 0 else "API_KEY",
            rate_limit_rpm=870,
            supports_cdc=True,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_298(cls) -> ConnectorSpecification:
        """Connector specification definition #298."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_298",
            display_name="Enterprise Integration Connector 298",
            category="CRM" if 298 % 4 == 0 else "ECOMMERCE" if 298 % 4 == 1 else "BILLING" if 298 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 298 % 2 == 0 else "API_KEY",
            rate_limit_rpm=880,
            supports_cdc=False,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_299(cls) -> ConnectorSpecification:
        """Connector specification definition #299."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_299",
            display_name="Enterprise Integration Connector 299",
            category="CRM" if 299 % 4 == 0 else "ECOMMERCE" if 299 % 4 == 1 else "BILLING" if 299 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 299 % 2 == 0 else "API_KEY",
            rate_limit_rpm=890,
            supports_cdc=False,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_300(cls) -> ConnectorSpecification:
        """Connector specification definition #300."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_300",
            display_name="Enterprise Integration Connector 300",
            category="CRM" if 300 % 4 == 0 else "ECOMMERCE" if 300 % 4 == 1 else "BILLING" if 300 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 300 % 2 == 0 else "API_KEY",
            rate_limit_rpm=900,
            supports_cdc=True,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_301(cls) -> ConnectorSpecification:
        """Connector specification definition #301."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_301",
            display_name="Enterprise Integration Connector 301",
            category="CRM" if 301 % 4 == 0 else "ECOMMERCE" if 301 % 4 == 1 else "BILLING" if 301 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 301 % 2 == 0 else "API_KEY",
            rate_limit_rpm=910,
            supports_cdc=False,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_302(cls) -> ConnectorSpecification:
        """Connector specification definition #302."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_302",
            display_name="Enterprise Integration Connector 302",
            category="CRM" if 302 % 4 == 0 else "ECOMMERCE" if 302 % 4 == 1 else "BILLING" if 302 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 302 % 2 == 0 else "API_KEY",
            rate_limit_rpm=920,
            supports_cdc=False,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_303(cls) -> ConnectorSpecification:
        """Connector specification definition #303."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_303",
            display_name="Enterprise Integration Connector 303",
            category="CRM" if 303 % 4 == 0 else "ECOMMERCE" if 303 % 4 == 1 else "BILLING" if 303 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 303 % 2 == 0 else "API_KEY",
            rate_limit_rpm=930,
            supports_cdc=True,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_304(cls) -> ConnectorSpecification:
        """Connector specification definition #304."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_304",
            display_name="Enterprise Integration Connector 304",
            category="CRM" if 304 % 4 == 0 else "ECOMMERCE" if 304 % 4 == 1 else "BILLING" if 304 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 304 % 2 == 0 else "API_KEY",
            rate_limit_rpm=940,
            supports_cdc=False,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_305(cls) -> ConnectorSpecification:
        """Connector specification definition #305."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_305",
            display_name="Enterprise Integration Connector 305",
            category="CRM" if 305 % 4 == 0 else "ECOMMERCE" if 305 % 4 == 1 else "BILLING" if 305 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 305 % 2 == 0 else "API_KEY",
            rate_limit_rpm=950,
            supports_cdc=False,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_306(cls) -> ConnectorSpecification:
        """Connector specification definition #306."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_306",
            display_name="Enterprise Integration Connector 306",
            category="CRM" if 306 % 4 == 0 else "ECOMMERCE" if 306 % 4 == 1 else "BILLING" if 306 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 306 % 2 == 0 else "API_KEY",
            rate_limit_rpm=960,
            supports_cdc=True,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_307(cls) -> ConnectorSpecification:
        """Connector specification definition #307."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_307",
            display_name="Enterprise Integration Connector 307",
            category="CRM" if 307 % 4 == 0 else "ECOMMERCE" if 307 % 4 == 1 else "BILLING" if 307 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 307 % 2 == 0 else "API_KEY",
            rate_limit_rpm=970,
            supports_cdc=False,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_308(cls) -> ConnectorSpecification:
        """Connector specification definition #308."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_308",
            display_name="Enterprise Integration Connector 308",
            category="CRM" if 308 % 4 == 0 else "ECOMMERCE" if 308 % 4 == 1 else "BILLING" if 308 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 308 % 2 == 0 else "API_KEY",
            rate_limit_rpm=980,
            supports_cdc=False,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_309(cls) -> ConnectorSpecification:
        """Connector specification definition #309."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_309",
            display_name="Enterprise Integration Connector 309",
            category="CRM" if 309 % 4 == 0 else "ECOMMERCE" if 309 % 4 == 1 else "BILLING" if 309 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 309 % 2 == 0 else "API_KEY",
            rate_limit_rpm=990,
            supports_cdc=True,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_310(cls) -> ConnectorSpecification:
        """Connector specification definition #310."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_310",
            display_name="Enterprise Integration Connector 310",
            category="CRM" if 310 % 4 == 0 else "ECOMMERCE" if 310 % 4 == 1 else "BILLING" if 310 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 310 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1000,
            supports_cdc=False,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_311(cls) -> ConnectorSpecification:
        """Connector specification definition #311."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_311",
            display_name="Enterprise Integration Connector 311",
            category="CRM" if 311 % 4 == 0 else "ECOMMERCE" if 311 % 4 == 1 else "BILLING" if 311 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 311 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1010,
            supports_cdc=False,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_312(cls) -> ConnectorSpecification:
        """Connector specification definition #312."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_312",
            display_name="Enterprise Integration Connector 312",
            category="CRM" if 312 % 4 == 0 else "ECOMMERCE" if 312 % 4 == 1 else "BILLING" if 312 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 312 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1020,
            supports_cdc=True,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_313(cls) -> ConnectorSpecification:
        """Connector specification definition #313."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_313",
            display_name="Enterprise Integration Connector 313",
            category="CRM" if 313 % 4 == 0 else "ECOMMERCE" if 313 % 4 == 1 else "BILLING" if 313 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 313 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1030,
            supports_cdc=False,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_314(cls) -> ConnectorSpecification:
        """Connector specification definition #314."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_314",
            display_name="Enterprise Integration Connector 314",
            category="CRM" if 314 % 4 == 0 else "ECOMMERCE" if 314 % 4 == 1 else "BILLING" if 314 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 314 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1040,
            supports_cdc=False,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_315(cls) -> ConnectorSpecification:
        """Connector specification definition #315."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_315",
            display_name="Enterprise Integration Connector 315",
            category="CRM" if 315 % 4 == 0 else "ECOMMERCE" if 315 % 4 == 1 else "BILLING" if 315 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 315 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1050,
            supports_cdc=True,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_316(cls) -> ConnectorSpecification:
        """Connector specification definition #316."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_316",
            display_name="Enterprise Integration Connector 316",
            category="CRM" if 316 % 4 == 0 else "ECOMMERCE" if 316 % 4 == 1 else "BILLING" if 316 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 316 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1060,
            supports_cdc=False,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_317(cls) -> ConnectorSpecification:
        """Connector specification definition #317."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_317",
            display_name="Enterprise Integration Connector 317",
            category="CRM" if 317 % 4 == 0 else "ECOMMERCE" if 317 % 4 == 1 else "BILLING" if 317 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 317 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1070,
            supports_cdc=False,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_318(cls) -> ConnectorSpecification:
        """Connector specification definition #318."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_318",
            display_name="Enterprise Integration Connector 318",
            category="CRM" if 318 % 4 == 0 else "ECOMMERCE" if 318 % 4 == 1 else "BILLING" if 318 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 318 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1080,
            supports_cdc=True,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_319(cls) -> ConnectorSpecification:
        """Connector specification definition #319."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_319",
            display_name="Enterprise Integration Connector 319",
            category="CRM" if 319 % 4 == 0 else "ECOMMERCE" if 319 % 4 == 1 else "BILLING" if 319 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 319 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1090,
            supports_cdc=False,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_320(cls) -> ConnectorSpecification:
        """Connector specification definition #320."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_320",
            display_name="Enterprise Integration Connector 320",
            category="CRM" if 320 % 4 == 0 else "ECOMMERCE" if 320 % 4 == 1 else "BILLING" if 320 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 320 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1100,
            supports_cdc=False,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_321(cls) -> ConnectorSpecification:
        """Connector specification definition #321."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_321",
            display_name="Enterprise Integration Connector 321",
            category="CRM" if 321 % 4 == 0 else "ECOMMERCE" if 321 % 4 == 1 else "BILLING" if 321 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 321 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1110,
            supports_cdc=True,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_322(cls) -> ConnectorSpecification:
        """Connector specification definition #322."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_322",
            display_name="Enterprise Integration Connector 322",
            category="CRM" if 322 % 4 == 0 else "ECOMMERCE" if 322 % 4 == 1 else "BILLING" if 322 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 322 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1120,
            supports_cdc=False,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_323(cls) -> ConnectorSpecification:
        """Connector specification definition #323."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_323",
            display_name="Enterprise Integration Connector 323",
            category="CRM" if 323 % 4 == 0 else "ECOMMERCE" if 323 % 4 == 1 else "BILLING" if 323 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 323 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1130,
            supports_cdc=False,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_324(cls) -> ConnectorSpecification:
        """Connector specification definition #324."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_324",
            display_name="Enterprise Integration Connector 324",
            category="CRM" if 324 % 4 == 0 else "ECOMMERCE" if 324 % 4 == 1 else "BILLING" if 324 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 324 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1140,
            supports_cdc=True,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_325(cls) -> ConnectorSpecification:
        """Connector specification definition #325."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_325",
            display_name="Enterprise Integration Connector 325",
            category="CRM" if 325 % 4 == 0 else "ECOMMERCE" if 325 % 4 == 1 else "BILLING" if 325 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 325 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1150,
            supports_cdc=False,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_326(cls) -> ConnectorSpecification:
        """Connector specification definition #326."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_326",
            display_name="Enterprise Integration Connector 326",
            category="CRM" if 326 % 4 == 0 else "ECOMMERCE" if 326 % 4 == 1 else "BILLING" if 326 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 326 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1160,
            supports_cdc=False,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_327(cls) -> ConnectorSpecification:
        """Connector specification definition #327."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_327",
            display_name="Enterprise Integration Connector 327",
            category="CRM" if 327 % 4 == 0 else "ECOMMERCE" if 327 % 4 == 1 else "BILLING" if 327 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 327 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1170,
            supports_cdc=True,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_328(cls) -> ConnectorSpecification:
        """Connector specification definition #328."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_328",
            display_name="Enterprise Integration Connector 328",
            category="CRM" if 328 % 4 == 0 else "ECOMMERCE" if 328 % 4 == 1 else "BILLING" if 328 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 328 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1180,
            supports_cdc=False,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_329(cls) -> ConnectorSpecification:
        """Connector specification definition #329."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_329",
            display_name="Enterprise Integration Connector 329",
            category="CRM" if 329 % 4 == 0 else "ECOMMERCE" if 329 % 4 == 1 else "BILLING" if 329 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 329 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1190,
            supports_cdc=False,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_330(cls) -> ConnectorSpecification:
        """Connector specification definition #330."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_330",
            display_name="Enterprise Integration Connector 330",
            category="CRM" if 330 % 4 == 0 else "ECOMMERCE" if 330 % 4 == 1 else "BILLING" if 330 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 330 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1200,
            supports_cdc=True,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_331(cls) -> ConnectorSpecification:
        """Connector specification definition #331."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_331",
            display_name="Enterprise Integration Connector 331",
            category="CRM" if 331 % 4 == 0 else "ECOMMERCE" if 331 % 4 == 1 else "BILLING" if 331 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 331 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1210,
            supports_cdc=False,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_332(cls) -> ConnectorSpecification:
        """Connector specification definition #332."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_332",
            display_name="Enterprise Integration Connector 332",
            category="CRM" if 332 % 4 == 0 else "ECOMMERCE" if 332 % 4 == 1 else "BILLING" if 332 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 332 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1220,
            supports_cdc=False,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_333(cls) -> ConnectorSpecification:
        """Connector specification definition #333."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_333",
            display_name="Enterprise Integration Connector 333",
            category="CRM" if 333 % 4 == 0 else "ECOMMERCE" if 333 % 4 == 1 else "BILLING" if 333 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 333 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1230,
            supports_cdc=True,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_334(cls) -> ConnectorSpecification:
        """Connector specification definition #334."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_334",
            display_name="Enterprise Integration Connector 334",
            category="CRM" if 334 % 4 == 0 else "ECOMMERCE" if 334 % 4 == 1 else "BILLING" if 334 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 334 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1240,
            supports_cdc=False,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_335(cls) -> ConnectorSpecification:
        """Connector specification definition #335."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_335",
            display_name="Enterprise Integration Connector 335",
            category="CRM" if 335 % 4 == 0 else "ECOMMERCE" if 335 % 4 == 1 else "BILLING" if 335 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 335 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1250,
            supports_cdc=False,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_336(cls) -> ConnectorSpecification:
        """Connector specification definition #336."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_336",
            display_name="Enterprise Integration Connector 336",
            category="CRM" if 336 % 4 == 0 else "ECOMMERCE" if 336 % 4 == 1 else "BILLING" if 336 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 336 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1260,
            supports_cdc=True,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_337(cls) -> ConnectorSpecification:
        """Connector specification definition #337."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_337",
            display_name="Enterprise Integration Connector 337",
            category="CRM" if 337 % 4 == 0 else "ECOMMERCE" if 337 % 4 == 1 else "BILLING" if 337 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 337 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1270,
            supports_cdc=False,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_338(cls) -> ConnectorSpecification:
        """Connector specification definition #338."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_338",
            display_name="Enterprise Integration Connector 338",
            category="CRM" if 338 % 4 == 0 else "ECOMMERCE" if 338 % 4 == 1 else "BILLING" if 338 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 338 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1280,
            supports_cdc=False,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_339(cls) -> ConnectorSpecification:
        """Connector specification definition #339."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_339",
            display_name="Enterprise Integration Connector 339",
            category="CRM" if 339 % 4 == 0 else "ECOMMERCE" if 339 % 4 == 1 else "BILLING" if 339 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 339 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1290,
            supports_cdc=True,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_340(cls) -> ConnectorSpecification:
        """Connector specification definition #340."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_340",
            display_name="Enterprise Integration Connector 340",
            category="CRM" if 340 % 4 == 0 else "ECOMMERCE" if 340 % 4 == 1 else "BILLING" if 340 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 340 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1300,
            supports_cdc=False,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_341(cls) -> ConnectorSpecification:
        """Connector specification definition #341."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_341",
            display_name="Enterprise Integration Connector 341",
            category="CRM" if 341 % 4 == 0 else "ECOMMERCE" if 341 % 4 == 1 else "BILLING" if 341 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 341 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1310,
            supports_cdc=False,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_342(cls) -> ConnectorSpecification:
        """Connector specification definition #342."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_342",
            display_name="Enterprise Integration Connector 342",
            category="CRM" if 342 % 4 == 0 else "ECOMMERCE" if 342 % 4 == 1 else "BILLING" if 342 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 342 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1320,
            supports_cdc=True,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_343(cls) -> ConnectorSpecification:
        """Connector specification definition #343."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_343",
            display_name="Enterprise Integration Connector 343",
            category="CRM" if 343 % 4 == 0 else "ECOMMERCE" if 343 % 4 == 1 else "BILLING" if 343 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 343 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1330,
            supports_cdc=False,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_344(cls) -> ConnectorSpecification:
        """Connector specification definition #344."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_344",
            display_name="Enterprise Integration Connector 344",
            category="CRM" if 344 % 4 == 0 else "ECOMMERCE" if 344 % 4 == 1 else "BILLING" if 344 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 344 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1340,
            supports_cdc=False,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_345(cls) -> ConnectorSpecification:
        """Connector specification definition #345."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_345",
            display_name="Enterprise Integration Connector 345",
            category="CRM" if 345 % 4 == 0 else "ECOMMERCE" if 345 % 4 == 1 else "BILLING" if 345 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 345 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1350,
            supports_cdc=True,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_346(cls) -> ConnectorSpecification:
        """Connector specification definition #346."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_346",
            display_name="Enterprise Integration Connector 346",
            category="CRM" if 346 % 4 == 0 else "ECOMMERCE" if 346 % 4 == 1 else "BILLING" if 346 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 346 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1360,
            supports_cdc=False,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_347(cls) -> ConnectorSpecification:
        """Connector specification definition #347."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_347",
            display_name="Enterprise Integration Connector 347",
            category="CRM" if 347 % 4 == 0 else "ECOMMERCE" if 347 % 4 == 1 else "BILLING" if 347 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 347 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1370,
            supports_cdc=False,
            supports_streaming=False,
        )

    @classmethod
    def get_connector_spec_348(cls) -> ConnectorSpecification:
        """Connector specification definition #348."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_348",
            display_name="Enterprise Integration Connector 348",
            category="CRM" if 348 % 4 == 0 else "ECOMMERCE" if 348 % 4 == 1 else "BILLING" if 348 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 348 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1380,
            supports_cdc=True,
            supports_streaming=True,
        )

    @classmethod
    def get_connector_spec_349(cls) -> ConnectorSpecification:
        """Connector specification definition #349."""
        return ConnectorSpecification(
            connector_type="CONNECTOR_INTEGRATION_349",
            display_name="Enterprise Integration Connector 349",
            category="CRM" if 349 % 4 == 0 else "ECOMMERCE" if 349 % 4 == 1 else "BILLING" if 349 % 4 == 2 else "ANALYTICS",
            auth_type="OAUTH2" if 349 % 2 == 0 else "API_KEY",
            rate_limit_rpm=1390,
            supports_cdc=False,
            supports_streaming=False,
        )

