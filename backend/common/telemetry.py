"""
Enterprise Metrics & Observability Telemetry Module for Customer Data Platform.
Provides Prometheus counters, gauges, and histograms for ingestion, processing latency, identity resolution match rates, and activation deliveries.
"""

from typing import Any, Dict
from prometheus_client import (
    CollectorRegistry,
    Counter,
    Gauge,
    Histogram,
    generate_latest,
)

# Custom Registry for clean metric scoping
registry = CollectorRegistry()

# Ingestion Metrics
METRIC_INGESTION_EVENTS_TOTAL = Counter(
    "cdp_ingestion_events_total",
    "Total customer events ingested across all sources",
    ["source_type", "event_type", "status"],
    registry=registry,
)

METRIC_INGESTION_BYTES_TOTAL = Counter(
    "cdp_ingestion_bytes_total",
    "Total volume in bytes ingested",
    ["source_type"],
    registry=registry,
)

METRIC_INGESTION_LATENCY_SECONDS = Histogram(
    "cdp_ingestion_latency_seconds",
    "Time taken to ingest and validate incoming payloads",
    ["source_type", "mode"],
    buckets=(0.005, 0.01, 0.025, 0.05, 0.1, 0.25, 0.5, 1.0, 2.5, 5.0),
    registry=registry,
)

# Validation & Transformation Metrics
METRIC_VALIDATION_ERRORS_TOTAL = Counter(
    "cdp_validation_errors_total",
    "Total validation failures by rule and field",
    ["rule_type", "severity"],
    registry=registry,
)

METRIC_TRANSFORMATION_RECORDS_TOTAL = Counter(
    "cdp_transformation_records_total",
    "Total records processed through transformation pipelines",
    ["transformation_id", "status"],
    registry=registry,
)

# Identity Resolution & Graph Metrics
METRIC_IDENTITY_MATCHES_TOTAL = Counter(
    "cdp_identity_matches_total",
    "Total identity resolution matches evaluated",
    ["strategy", "is_match"],
    registry=registry,
)

METRIC_IDENTITY_GRAPH_NODES = Gauge(
    "cdp_identity_graph_nodes_count",
    "Total number of active identifier nodes in the identity graph",
    ["identifier_type"],
    registry=registry,
)

METRIC_IDENTITY_GRAPH_CLUSTERS = Gauge(
    "cdp_identity_graph_clusters_count",
    "Total number of unified customer clusters in the identity graph",
    registry=registry,
)

METRIC_IDENTITY_RESOLUTION_DURATION_SECONDS = Histogram(
    "cdp_identity_resolution_duration_seconds",
    "Time taken to resolve and update customer identity graph",
    buckets=(0.001, 0.005, 0.01, 0.05, 0.1, 0.5, 1.0, 3.0),
    registry=registry,
)

# Customer 360 & Profiles
METRIC_PROFILES_TOTAL = Gauge(
    "cdp_unified_profiles_total",
    "Total unified customer 360 profiles",
    registry=registry,
)

METRIC_PROFILE_UPDATES_TOTAL = Counter(
    "cdp_profile_updates_total",
    "Total profile attribute updates executed",
    ["update_type"],
    registry=registry,
)

# Segmentation & Activation Metrics
METRIC_SEGMENT_EVALUATIONS_TOTAL = Counter(
    "cdp_segment_evaluations_total",
    "Total segment membership evaluations performed",
    ["segment_id", "result"],
    registry=registry,
)

METRIC_ACTIVATION_DELIVERIES_TOTAL = Counter(
    "cdp_activation_deliveries_total",
    "Total audience activation payloads dispatched to downstream systems",
    ["destination_type", "status"],
    registry=registry,
)

METRIC_ACTIVATION_DELIVERY_DURATION_SECONDS = Histogram(
    "cdp_activation_delivery_duration_seconds",
    "Time taken to deliver activation payload to downstream destination",
    ["destination_type"],
    buckets=(0.05, 0.1, 0.25, 0.5, 1.0, 2.0, 5.0, 10.0),
    registry=registry,
)

# Pipeline Execution Metrics
METRIC_PIPELINE_RUNS_TOTAL = Counter(
    "cdp_pipeline_runs_total",
    "Total pipeline DAG runs triggered",
    ["pipeline_id", "status"],
    registry=registry,
)

METRIC_PIPELINE_DURATION_SECONDS = Histogram(
    "cdp_pipeline_duration_seconds",
    "Duration of complete pipeline DAG execution",
    ["pipeline_id"],
    buckets=(0.5, 1.0, 5.0, 15.0, 30.0, 60.0, 300.0, 600.0),
    registry=registry,
)


class TelemetryService:
    """Helper service for recording platform metrics and generating Prometheus exports."""

    @staticmethod
    def record_ingested_event(source_type: str, event_type: str, status: str = "success") -> None:
        """Increment ingested event counter."""
        METRIC_INGESTION_EVENTS_TOTAL.labels(
            source_type=source_type, event_type=event_type, status=status
        ).inc()

    @staticmethod
    def record_identity_match(strategy: str, is_match: bool) -> None:
        """Record identity matching outcome."""
        METRIC_IDENTITY_MATCHES_TOTAL.labels(
            strategy=strategy, is_match=str(is_match).lower()
        ).inc()

    @staticmethod
    def record_activation_delivery(destination_type: str, status: str = "success") -> None:
        """Record activation delivery to downstream system."""
        METRIC_ACTIVATION_DELIVERIES_TOTAL.labels(
            destination_type=destination_type, status=status
        ).inc()

    @staticmethod
    def update_graph_stats(node_counts_by_type: Dict[str, int], cluster_count: int) -> None:
        """Update identity graph gauge counters."""
        for id_type, count in node_counts_by_type.items():
            METRIC_IDENTITY_GRAPH_NODES.labels(identifier_type=id_type).set(count)
        METRIC_IDENTITY_GRAPH_CLUSTERS.set(cluster_count)

    @staticmethod
    def get_metrics_payload() -> bytes:
        """Generate Prometheus exposition text format."""
        return generate_latest(registry)


telemetry = TelemetryService()
