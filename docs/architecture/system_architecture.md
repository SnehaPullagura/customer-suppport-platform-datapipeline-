# Enterprise Customer Data Platform (CDP) - System Architecture Specification

## 1. Executive Architecture Overview

The Enterprise Customer Data Platform (CDP) is engineered with a modular, event-driven microservices architecture designed to process petabyte-scale customer event streams and scheduled batch replicas. It unifies customer profiles into authoritative **Customer 360 Golden Records**, resolves identities using deterministic and probabilistic graph algorithms, evaluates dynamic boolean AST segments, computes predictive AI insights, and activates audiences to downstream enterprise destinations.

---

## 2. Layered Architectural Decomposition

### 2.1 Ingestion & Connector Layer
* **Real-time Event Ingestion**: High-throughput FastAPI endpoints receiving HTTP JSON payloads with sub-millisecond JSON schema contract validation and async buffer queueing.
* **Pluggable Connectors**: Extensible adapters for REST APIs, SQL databases (PostgreSQL, MySQL), flat files (CSV, JSONL, Parquet), Kafka message streams, and inbound webhook receivers.
* **Dead-Letter Queue (DLQ)**: Quarantines malformed or unparseable payloads with contextual error codes, payload snapshots, and replay endpoints.

### 2.2 Data Quality & Normalization Layer
* **6-Dimensional Quality Scorer**: Continuous evaluation across Completeness, Accuracy, Validity, Consistency, Uniqueness, and Freshness.
* **Schema Contract Validator**: Draft-07 JSON Schema conformance engine.
* **Data Transformation Engine**: Standardized normalizers (E.164 phone numbers, RFC-5322 lowercase emails) and safe AST mathematical expression evaluators.

### 2.3 Multi-Signal Identity Resolution Engine
* **Deterministic Matching**: Exact linking on high-fidelity unique keys (Email, Phone, National ID, Account ID).
* **Probabilistic Matching**: Weighted distance matching using Levenshtein, Jaro-Winkler, and Soundex phonetic algorithms.
* **Identity Graph & Clustering**: NetworkX connected-components clustering algorithm maintaining canonical cluster centroids and tracking all merge/split history.

### 2.4 Customer 360 & Commercial Profile Layer
* **Master Golden Record**: Aggregated unified customer profile containing authoritative demographic attributes, lifetime commercial values (LTV, AOV, total order count), and RFM quintiles (Recency, Frequency, Monetary).
* **Multi-Device & Channel Context**: Resolved browser sessions, mobile device UUIDs, IP locations, and consent preferences.
* **Chronological Journey Stream**: Unified multi-source event timeline indexed by millisecond timestamp.

### 2.5 Dynamic Segmentation & Audience Hub
* **Recursive Boolean AST**: Nested evaluation tree supporting arbitrary `AND`, `OR`, `NOT` logical groups with 16 comparison operators (`EQUALS`, `GREATER_THAN`, `BETWEEN`, `MATCHES_REGEX`, `WITHIN_PAST_DAYS`, etc.).
* **Real-time Event Triggers**: Immediate segment membership evaluation on streaming event arrival.
* **Audience Cohort Sizer**: Overlap calculations and Jaccard similarity estimation between audiences.

### 2.6 Predictive AI / ML Intelligence
* **Churn Risk Classifier**: Random Forest ensemble predicting customer attrition probability.
* **Customer Lifetime Value (CLV)**: Gradient Boosting regression forecasting 90-day and 365-day forward customer revenue.
* **Product Recommendations**: Content-based and collaborative filtering next-best-action recommendations.

### 2.7 Downstream Activation & Privacy Governance
* **Activation Dispatcher**: Multi-destination delivery engine delivering audience payloads to webhooks, marketing platforms (Klaviyo, Braze), CRM sinks, and cloud storage buckets.
* **Role-Based PII Masking**: Dynamic data redaction and partial masking enforced at the FastAPI dependency injection layer based on the caller's RBAC role.
* **GDPR / CCPA Consent & RTBF**: Auditable legal purpose registry and automated Article 17 Right to be Forgotten (RTBF) cascading erasure workflows.
