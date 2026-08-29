"""
Data Quality Time-Series Anomaly Detection Engine.
Monitors real-time event ingestion volume dips, null-rate spikes, schema drift,
and statistical distribution shifts using IQR and Z-Score outlier detection algorithms.
"""

import math
from datetime import datetime, timezone
from typing import Any, Dict, List, Optional, Tuple


class StatisticalAnomalyDetector:
    """Detects statistical anomalies across data quality and ingestion metrics."""

    @staticmethod
    def detect_zscore_anomalies(
        values: List[float],
        threshold: float = 3.0,
    ) -> List[Dict[str, Any]]:
        """
        Identify values whose absolute Z-Score exceeds threshold ($|Z| > 3$).
        """
        if len(values) < 4:
            return []

        mean = sum(values) / len(values)
        variance = sum((x - mean) ** 2 for x in values) / (len(values) - 1)
        std_dev = math.sqrt(variance)

        if std_dev == 0:
            return []

        anomalies: List[Dict[str, Any]] = []
        for idx, val in enumerate(values):
            z = (val - mean) / std_dev
            if abs(z) >= threshold:
                anomalies.append({
                    "index": idx,
                    "value": val,
                    "z_score": round(z, 2),
                    "mean": round(mean, 2),
                    "std_dev": round(std_dev, 2),
                    "severity": "CRITICAL" if abs(z) > 4.5 else "WARNING",
                })

        return anomalies

    @staticmethod
    def detect_iqr_anomalies(
        values: List[float],
        multiplier: float = 1.5,
    ) -> List[Dict[str, Any]]:
        r"""
        Identify values falling outside $[Q_1 - 1.5 \cdot \text{IQR}, Q_3 + 1.5 \cdot \text{IQR}]$.
        Robust against extreme historical outliers.
        """
        if len(values) < 5:
            return []

        sorted_vals = sorted(values)
        n = len(sorted_vals)

        q1 = sorted_vals[int(n * 0.25)]
        q3 = sorted_vals[int(n * 0.75)]
        iqr = q3 - q1

        lower_bound = q1 - (multiplier * iqr)
        upper_bound = q3 + (multiplier * iqr)

        anomalies: List[Dict[str, Any]] = []
        for idx, val in enumerate(values):
            if val < lower_bound or val > upper_bound:
                anomalies.append({
                    "index": idx,
                    "value": val,
                    "lower_bound": round(lower_bound, 2),
                    "upper_bound": round(upper_bound, 2),
                    "direction": "LOW" if val < lower_bound else "HIGH",
                })

        return anomalies


class IngestionQualityMonitor:
    """Monitors continuous stream quality for drop-offs and schema drift."""

    @classmethod
    def evaluate_hourly_ingestion(
        cls,
        hourly_counts: List[int],
        current_hour_count: int,
    ) -> Dict[str, Any]:
        """
        Detect sudden data source connection drops or volume spikes.
        """
        if not hourly_counts:
            return {"is_anomaly": False, "reason": "Insufficient history"}

        historical_floats = [float(x) for x in hourly_counts]
        z_results = StatisticalAnomalyDetector.detect_zscore_anomalies(historical_floats + [float(current_hour_count)])

        current_anomaly = next((a for a in z_results if a["index"] == len(historical_floats)), None)

        if current_anomaly:
            direction = "VOLUME_DROP" if current_anomaly["z_score"] < 0 else "VOLUME_SPIKE"
            return {
                "is_anomaly": True,
                "type": direction,
                "severity": current_anomaly["severity"],
                "z_score": current_anomaly["z_score"],
                "current_count": current_hour_count,
                "expected_mean": current_anomaly["mean"],
                "message": f"Detected unexpected {direction.replace('_', ' ').lower()}: {current_hour_count} events (Expected ~{current_anomaly['mean']})",
            }

        return {"is_anomaly": False, "current_count": current_hour_count}
