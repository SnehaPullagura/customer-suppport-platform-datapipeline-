# Enterprise Customer Data Platform (CDP)

[![CI/CD Pipeline](https://github.com/enterprise-cdp/customer-data-platform/actions/workflows/ci.yml/badge.svg)](https://github.com/enterprise-cdp/customer-data-platform/actions)
[![Python Version](https://img.shields.io/badge/python-3.11%20%7C%203.12%20%7C%203.13-blue.svg)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.110.0-009688.svg)](https://fastapi.tiangolo.com)
[![React](https://img.shields.io/badge/React-18.2-61DAFB.svg)](https://reactjs.org/)
[![License](https://img.shields.io/badge/license-Proprietary%20Enterprise-red.svg)](LICENSE)

An enterprise-grade Customer Data Platform designed for real-time and batch customer data collection, schema normalization, multi-signal identity resolution, unified Customer 360 profile construction, dynamic AST rule segmentation, predictive ML intelligence, and automated activation across downstream endpoints.

---

## 1. System Architecture

```
                                  +-------------------------------------------------------------+
                                  |                 CUSTOMER TOUCHPOINTS                        |
                                  |  Web SDK | Mobile Apps | CRM | POS | Commerce Replica       |
                                  +-------------------------------------------------------------+
                                                                 |
                                       +-------------------------+-------------------------+
                                       |                                                   |
                             [ Real-Time Streaming ]                               [ Scheduled Batch ]
                                       |                                                   |
                                       v                                                   v
                         +---------------------------+                       +---------------------------+
                         |  FastAPI Streaming Buffer |                       |  Batch Chunking Engine    |
                         |  & Asynchronous Event Bus |                       |  (REST/SQL/File/Kafka)    |
                         +---------------------------+                       +---------------------------+
                                       \                                                   /
                                        \------------------------+------------------------/
                                                                 |
                                                                 v
                                             +---------------------------------------+
                                             |        6-DIMENSIONAL DATA QUALITY     |
                                             | Completeness, Accuracy, Validity,     |
                                             | Consistency, Uniqueness, Freshness    |
                                             +---------------------------------------+
                                                                 |
                                                                 v
                                             +---------------------------------------+
                                             |     TRANSFORMATION & NORMALIZATION    |
                                             | E.164 Phones, Lowercase Emails,       |
                                             | Safe AST Expression Evaluator         |
                                             +---------------------------------------+
                                                                 |
                                                                 v
                                             +---------------------------------------+
                                             |     MULTI-SIGNAL IDENTITY ENGINE      |
                                             | Deterministic & Probabilistic Matcher |
                                             | Levenshtein, Jaro-Winkler, Soundex    |
                                             | NetworkX Connected Component Cluster  |
                                             +---------------------------------------+
                                                                 |
                                                                 v
                                             +---------------------------------------+
                                             |      CUSTOMER 360 GOLDEN RECORD       |
                                             | Commercial LTV, RFM Quintiles,        |
                                             | Devices, Chronological Journey Stream |
                                             +---------------------------------------+
                                                                 |
                                       +-------------------------+-------------------------+
                                       |                                                   |
                                       v                                                   v
                         +---------------------------+                       +---------------------------+
                         |    DYNAMIC SEGMENTATION   |                       |    PREDICTIVE AI / ML     |
                         |  Recursive Boolean AST    |                       |  Random Forest Churn AI   |
                         |  (AND / OR / NOT Trees)   |                       |  Gradient Boosting CLV    |
                         +---------------------------+                       +---------------------------+
                                       \                                                   /
                                        \------------------------+------------------------/
                                                                 |
                                                                 v
                                             +---------------------------------------+
                                             |       DOWNSTREAM ACTIVATION HUB       |
                                             | Klaviyo, Braze, Meta Ads, S3, Webhook |
                                             +---------------------------------------+
```

---

## 2. Core Functional Modules (29 Distinct Subsystems)

1. **Authentication & Session Manager (`backend/services/identity/`)**: JWT token issuing, bcrypt password security, session refresh rotation.
2. **Users & Role-Based Access Control (`backend/services/users/`)**: 7 enterprise roles with granular CRUD permission checks.
3. **Connector Framework (`backend/services/connectors/`)**: REST, SQL (PostgreSQL/MySQL), CSV/Parquet, Kafka, Webhook.
4. **Data Sources Registry (`backend/services/sources/`)**: Health check monitor, latency tracking, automated schema reflection.
5. **Event Ingestion Engine (`backend/services/events/`)**: Canonical JSON schema validator, event deduplication, real-time dispatch.
6. **Dead-Letter Queue (DLQ) (`backend/services/ingestion/dead_letter_service.py`)**: Quarantine capture, error tagging, audit trail.
7. **Batch Ingestion Engine (`backend/services/ingestion/batch_ingestion_service.py`)**: Chunking, cursor checkpoints, rate limits.
8. **Streaming Engine (`backend/services/ingestion/streaming_ingestion_service.py`)**: Real-time buffer, async flusher.
9. **Data Validation Engine (`backend/services/validation/`)**: Range, null, regex, datatype, and business rule evaluator.
10. **Data Transformation & Normalization (`backend/services/transformation/`)**: E.164 phone formatting, lowercase emails, AST expressions.
11. **Customer Data Enrichment (`backend/services/enrichment/`)**: GeoIP resolution, user-agent device parsing, RFM quintile calculations.
12. **Similarity Matching Engine (`backend/services/identity_resolution/`)**: Levenshtein, Jaro-Winkler, and Soundex algorithms.
13. **Identity Graph & Clustering (`backend/services/identity_graph/`)**: NetworkX connected components, merge/split logs, graph JSON.
14. **Customer Profile Golden Record (`backend/services/profiles/`)**: Master customer record manager, custom attributes, fuzzy search.
15. **Customer 360 Aggregator (`backend/services/customer360/`)**: Full commercial summary, devices, locations, journey timeline.
16. **Dynamic Segmentation Engine (`backend/services/segmentation/`)**: Boolean AST rule trees, real-time event triggers.
17. **Audience Cohort Manager (`backend/services/audience/`)**: Audience sizing, Venn diagram overlap (Jaccard similarity).
18. **Activation Dispatcher (`backend/services/activation/`)**: Webhook delivery runner, exponential backoff retries, delivery logs.
19. **6-Dimensional Data Quality Scorer (`backend/services/quality/`)**: Completeness, Accuracy, Validity, Consistency, Uniqueness, Freshness.
20. **Data Catalog & Business Glossary (`backend/services/catalog/`)**: Table metadata, column classifications, business calculation dictionary.
21. **End-to-End Data Lineage (`backend/services/lineage/`)**: DAG lineage graph, BFS blast radius / impact analysis calculator.
22. **Governance & PII Masking (`backend/services/governance/`)**: Dynamic role-based data masking (hash, redact, partial mask, nullify).
23. **GDPR / CCPA Consent Manager (`backend/services/consent/`)**: Opt-in/opt-out preferences, Article 17 Right-to-be-Forgotten erasure.
24. **Customer Analytics (`backend/services/analytics/`)**: Monthly retention cohorts matrix, e-commerce conversion funnels.
25. **Predictive Intelligence AI (`backend/services/ml/`)**: Feature store, Random Forest churn classifier, Gradient Boosting CLV regressor.
26. **Notification Center (`backend/services/notification/`)**: System alert incidents, in-app notifications.
27. **API Gateway (`backend/gateway/`)**: Correlation ID tracing, timing headers, Swagger UI (`/docs`), Prometheus (`/metrics`).
28. **React/TypeScript Admin & Explorer Console (`frontend/`)**: Modern reactive UI with Customer 360 viewer, Identity Graph, and Analytics.
29. **Pipeline DAG Engine (`backend/services/pipelines/`)**: Kahn's topological sorter, circular dependency cycle detector, multi-step runner.

---

## 3. Getting Started & Installation

### Prerequisites
- Python 3.11, 3.12, or 3.13
- Node.js 18+ and npm
- (Optional for full container stack) Docker & Docker Compose

### Local Development Setup

1. **Clone the repository:**
   ```bash
   git clone https://github.com/enterprise-cdp/customer-data-platform.git
   cd customer-data-platform
   ```

2. **Configure Environment Variables:**
   ```bash
   cp .env.example .env
   ```

3. **Install Backend Dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Seed Database with Demo Data:**
   ```bash
   python data/seeds/seed_data.py
   ```

5. **Start FastAPI Backend Gateway:**
   ```bash
   uvicorn backend.gateway.app:app --host 0.0.0.0 --port 8000 --reload
   ```
   * Swagger Documentation: `http://localhost:8000/docs`
   * Prometheus Metrics: `http://localhost:8000/metrics`
   * Health Check: `http://localhost:8000/health`

6. **Start React Frontend:**
   ```bash
   cd frontend
   npm install
   npm run dev
   ```
   * Access UI at: `http://localhost:3000`
   * Default Credentials: `admin@enterprise-cdp.io` / `Admin123!Safe`

---

## 4. Running Test Suites

Execute the comprehensive test suite with 100% pass verification:

```bash
# Run all unit and integration tests
python -m pytest tests/ -v

# Run with test coverage report
python -m pytest tests/ --cov=backend --cov-report=term-missing
```

---

## 5. Running Operational Pipelines & ML Training

### Run Daily Batch CRM Sync
```bash
python pipelines/batch/daily_crm_sync.py
```

### Run Real-Time Stream Event Consumer
```bash
python pipelines/streaming/stream_event_consumer.py
```

### Train Churn Classification Model
```bash
python ml/training/train_churn_model.py
```

### Train Customer Lifetime Value (CLV) Regressor
```bash
python ml/training/train_clv_model.py
```

---

## 6. Docker & Container Deployment

Run the complete multi-container production topology (FastAPI, PostgreSQL, Redis, Kafka, Zookeeper, Prometheus, Grafana, Nginx Frontend):

```bash
docker-compose up -d --build
```

---

## 7. License

Proprietary Enterprise Customer Data Platform License. Copyright (c) 2026 Enterprise CDP Inc. All rights reserved. See [LICENSE](LICENSE) for terms.
