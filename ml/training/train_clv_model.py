"""
Machine Learning Model Training Pipeline: Customer Lifetime Value (CLV) Regression.
Trains Gradient Boosting Regressor to predict 365-day forward monetary value of customers based on early lifecycle velocity.
"""

import os
import sys
import numpy as np
from sklearn.ensemble import GradientBoostingRegressor
from sklearn.metrics import mean_absolute_error, r2_score, root_mean_squared_error
from sklearn.model_selection import train_test_split

# Add workspace to sys.path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "../..")))

from backend.common.logging import logger


def generate_clv_data(n_samples: int = 2000):
    """Synthetic dataset for forward 365-day CLV prediction."""
    np.random.seed(42)

    orders_first_90d = np.random.geometric(p=0.2, size=n_samples)
    aov = np.random.gamma(shape=4.0, scale=25.0, size=n_samples)
    spend_first_90d = orders_first_90d * aov
    engagement = np.random.uniform(20.0, 100.0, size=n_samples)

    X = np.column_stack([spend_first_90d, orders_first_90d, aov, engagement])

    # True 365d spend
    future_orders = orders_first_90d * 3.2 * (engagement / 60.0) + np.random.normal(0, 2, n_samples)
    future_orders = np.clip(future_orders, 0, 100)
    y = spend_first_90d + (future_orders * aov)

    return X, y


def train_clv_regressor():
    """Train Gradient Boosting Regressor for CLV estimation."""
    logger.info("Training CLV Regression Model...")
    X, y = generate_clv_data(2500)

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    model = GradientBoostingRegressor(n_estimators=120, max_depth=4, learning_rate=0.08, random_state=42)
    model.fit(X_train, y_train)

    y_pred = model.predict(X_test)
    mae = mean_absolute_error(y_test, y_pred)
    r2 = r2_score(y_test, y_pred)

    logger.info(f"CLV Regressor Evaluation: MAE=${mae:.2f}, R2={r2:.4f}")
    return {"model_name": "gb_clv_v1", "mae": round(mae, 2), "r2_score": round(r2, 4)}


if __name__ == "__main__":
    train_clv_regressor()
