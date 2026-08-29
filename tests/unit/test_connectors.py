"""
Unit Tests for Connector Framework (REST, SQL, CSV/File, Kafka, Webhook).
"""

import pytest
from backend.services.connectors.file_connector import FileConnector
from backend.services.connectors.rest_connector import RestConnector
from backend.services.connectors.webhook_connector import WebhookConnector


@pytest.mark.asyncio
async def test_rest_connector_initialization():
    config = {
        "base_url": "https://api.mockcrm.io/v1",
        "endpoint_path": "/contacts",
        "auth_type": "BEARER",
        "token": "test_token_secret_123",
    }
    connector = RestConnector(config)
    assert connector.base_url == "https://api.mockcrm.io/v1"
    assert connector.auth_type == "BEARER"


@pytest.mark.asyncio
async def test_file_connector_csv_reading(tmp_path):
    csv_file = tmp_path / "test_leads.csv"
    csv_file.write_text("first_name,last_name,email,ltv\nAlice,Smith,alice@example.com,500\nBob,Jones,bob@example.com,750\n")

    config = {
        "file_path": str(csv_file),
        "file_format": "csv",
        "delimiter": ",",
        "has_header": True,
    }
    connector = FileConnector(config)
    await connector.connect()
    is_auth = await connector.authenticate()
    assert is_auth is True

    records = []
    async for batch in connector.extract("test_leads"):
        records.extend(batch)

    assert len(records) == 2
    assert records[0]["email"] == "alice@example.com"


@pytest.mark.asyncio
async def test_webhook_connector_signature_verification():
    connector = WebhookConnector({"secret_key": "webhook_secret_key_999"})
    payload = b'{"event":"customer_updated","id":"123"}'
    
    import hmac
    import hashlib
    valid_sig = hmac.new(b"webhook_secret_key_999", payload, hashlib.sha256).hexdigest()

    assert connector.verify_signature(payload, valid_sig) is True
    assert connector.verify_signature(payload, "invalid_sig_123") is False
