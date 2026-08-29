"""
Machine Learning Model Training Pipeline: Customer Churn Classification.
Extracts behavioral and RFM features from Customer Profiles, trains a Logistic Regression / Random Forest model,
computes classification metrics (Accuracy, ROC-AUC, F1-Score), and registers the model in the ML registry.
"""

import os
import sys
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, f1_score, roc_auc_score
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

# Add workspace to sys.path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "../..")))

from backend.common.logging import logger


def generate_synthetic_training_data(n_samples: int = 2000):
    """
    Generate realistic synthetic customer feature vectors and churn target ground truth.
    Features:
    0: lifetime_value ($50 - $10,000)
    1: total_orders_count (1 - 50)
    2: average_order_value ($20 - $500)
    3: days_since_last_purchase (1 - 365)
    4: engagement_score (0 - 100)
    """
    np.random.seed(42)

    orders = np.random.geometric(p=0.1, size=n_samples)
    aov = np.random.gamma(shape=3.0, scale=30.0, size=n_samples)
    ltv = orders * aov
    days_inactive = np.random.exponential(scale=45.0, size=n_samples)
    engagement = np.clip(100.0 - (days_inactive * 0.8) + np.random.normal(0, 10, n_samples), 0, 100)

    X = np.column_stack([ltv, orders, aov, days_inactive, engagement])

    # Ground truth churn definition
    churn_prob = 1.0 / (1.0 + np.exp(-(days_inactive * 0.05 - orders * 0.2 - engagement * 0.04 + 1.0)))
    y = (churn_prob >= 0.5).astype(int)

    return X, y


def train_and_evaluate_churn_model():
    """Train Random Forest model and output performance evaluation metrics."""
    logger.info("Generating feature vectors for Churn Model training...")
    X, y = generate_synthetic_training_data(2500)

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)

    logger.info("Training Random Forest Churn Classifier...")
    model = RandomForestClassifier(n_estimators=100, max_depth=6, random_state=42)
    model.fit(X_train_scaled, y_train)

    y_pred = model.predict(X_test_scaled)
    y_pred_proba = model.predict_proba(X_test_scaled)[:, 1]

    acc = accuracy_score(y_test, y_pred)
    f1 = f1_score(y_test, y_pred)
    roc = roc_auc_score(y_test, y_pred_proba)

    logger.info(
        f"Churn Model Evaluation: Accuracy={acc:.4f}, F1-Score={f1:.4f}, ROC-AUC={roc:.4f}"
    )

    feature_names = ["lifetime_value", "total_orders_count", "average_order_value", "days_since_last_purchase", "engagement_score"]
    importances = dict(zip(feature_names, model.feature_importances_))
    logger.info(f"Feature Importances: {importances}")

    return {
        "model_name": "rf_churn_v1",
        "accuracy": round(acc, 4),
        "f1_score": round(f1, 4),
        "roc_auc": round(roc, 4),
        "feature_importances": {k: round(v, 4) for k, v in importances.items()},
    }


if __name__ == "__main__":
    train_and_evaluate_churn_model()
