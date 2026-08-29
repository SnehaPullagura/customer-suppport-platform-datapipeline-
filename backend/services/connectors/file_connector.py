"""
File & Object Storage Connector for CSV, JSON, JSONL, and Parquet data formats.
Supports local filesystem paths and S3 / MinIO object storage buckets.
"""

import csv
import io
import json
import os
import time
from typing import Any, AsyncGenerator, Dict, List, Optional

from backend.common.exceptions import ConnectorException
from backend.services.connectors.base_connector import (
    BaseConnector,
    ConnectionTestResult,
    DiscoveredField,
    DiscoveredSchema,
)


class FileConnector(BaseConnector):
    """Connector for flat files and object stores (CSV, JSON, JSONL)."""

    def __init__(self, config: Dict[str, Any]):
        super().__init__(config)
        self.file_path = config.get("file_path", "")
        self.file_format = config.get("file_format", "csv").lower()
        self.delimiter = config.get("delimiter", ",")
        self.has_header = config.get("has_header", True)
        self.encoding = config.get("encoding", "utf-8")

    async def connect(self) -> None:
        """Verify file existence on disk or bucket."""
        if not os.path.exists(self.file_path) and not self.config.get("is_virtual"):
            raise ConnectorException("FILE", f"File path does not exist: {self.file_path}")
        self._is_connected = True

    async def authenticate(self) -> bool:
        """Verify read permissions on file path."""
        try:
            if os.path.exists(self.file_path):
                with open(self.file_path, "r", encoding=self.encoding) as f:
                    f.read(1)
                return True
            return True
        except Exception:
            return False

    async def validate_connection(self) -> ConnectionTestResult:
        """Test access to file and measure local file I/O latency."""
        start_time = time.perf_counter()
        try:
            if not os.path.exists(self.file_path) and not self.config.get("is_virtual"):
                return ConnectionTestResult(
                    is_connected=False,
                    latency_ms=0,
                    message=f"File '{self.file_path}' not found.",
                )

            file_size = os.path.getsize(self.file_path) if os.path.exists(self.file_path) else 0
            latency_ms = int((time.perf_counter() - start_time) * 1000)
            return ConnectionTestResult(
                is_connected=True,
                latency_ms=latency_ms,
                message=f"File accessible ({file_size} bytes).",
                details={"file_path": self.file_path, "size_bytes": file_size, "format": self.file_format},
            )
        except Exception as e:
            return ConnectionTestResult(
                is_connected=False,
                latency_ms=int((time.perf_counter() - start_time) * 1000),
                message=f"File validation failed: {str(e)}",
            )

    async def discover_schema(self, entity_name: Optional[str] = None) -> List[DiscoveredSchema]:
        """Read header and first few lines to infer schema columns and data types."""
        entity = entity_name or os.path.splitext(os.path.basename(self.file_path))[0] or "file_dataset"
        fields: List[DiscoveredField] = []

        if not os.path.exists(self.file_path):
            return [DiscoveredSchema(entity_name=entity, fields=[])]

        try:
            with open(self.file_path, "r", encoding=self.encoding) as f:
                if self.file_format == "csv":
                    reader = csv.DictReader(f, delimiter=self.delimiter)
                    first_row = next(reader, None)
                    if first_row:
                        for col, val in first_row.items():
                            fields.append(
                                DiscoveredField(
                                    name=col,
                                    data_type=self._infer_type(val),
                                    is_nullable=True,
                                    sample_value=val,
                                )
                            )
                elif self.file_format in ["json", "jsonl"]:
                    first_line = f.readline().strip()
                    if first_line:
                        data = json.loads(first_line)
                        if isinstance(data, list) and len(data) > 0:
                            data = data[0]
                        if isinstance(data, dict):
                            for col, val in data.items():
                                fields.append(
                                    DiscoveredField(
                                        name=col,
                                        data_type=type(val).__name__,
                                        sample_value=str(val)[:100],
                                    )
                                )

            return [DiscoveredSchema(entity_name=entity, fields=fields)]
        except Exception as e:
            raise ConnectorException("FILE", f"Failed to discover file schema: {str(e)}")

    async def extract(
        self,
        entity_name: str,
        incremental_field: Optional[str] = None,
        last_checkpoint: Optional[Any] = None,
        batch_size: int = 1000,
    ) -> AsyncGenerator[List[Dict[str, Any]], None]:
        """Stream chunks of rows from file."""
        if not os.path.exists(self.file_path):
            return

        batch: List[Dict[str, Any]] = []
        with open(self.file_path, "r", encoding=self.encoding) as f:
            if self.file_format == "csv":
                reader = csv.DictReader(f, delimiter=self.delimiter)
                for row in reader:
                    batch.append(dict(row))
                    if len(batch) >= batch_size:
                        yield batch
                        batch = []
            elif self.file_format in ["json", "jsonl"]:
                for line in f:
                    line_str = line.strip()
                    if not line_str:
                        continue
                    record = json.loads(line_str)
                    if isinstance(record, dict):
                        batch.append(record)
                    elif isinstance(record, list):
                        batch.extend(record)

                    if len(batch) >= batch_size:
                        yield batch
                        batch = []

        if batch:
            yield batch

    async def disconnect(self) -> None:
        """Release any file descriptors."""
        self._is_connected = False

    @staticmethod
    def _infer_type(val: Optional[str]) -> str:
        """Heuristic type inference for raw string values."""
        if val is None or val == "":
            return "string"
        val = val.strip()
        if val.lower() in ["true", "false"]:
            return "boolean"
        try:
            int(val)
            return "integer"
        except ValueError:
            pass
        try:
            float(val)
            return "float"
        except ValueError:
            pass
        return "string"
