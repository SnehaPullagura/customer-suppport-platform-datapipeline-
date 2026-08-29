# Enterprise Customer Data Platform - Deployment & Operations Runbook

## 1. Release Strategy & Prerequisites

### 1.1 Prerequisites
* Production Kubernetes Cluster (EKS / GKE / AKS / On-Prem v1.28+)
* PostgreSQL 16+ Managed Cluster with `pgcrypto` extension
* Redis 7.2+ Cluster for session and distributed lock caching
* Apache Kafka 3.6+ or Confluent Cloud Cluster
* Container Registry with access to `enterprise-cdp/backend` and `enterprise-cdp/frontend`

---

## 2. Zero-Downtime Rolling Deployment Workflow

### Step 1: Pre-Flight Verification & Database Migrations
Execute Alembic database schema migrations before initiating pod rolling updates:

```bash
# Run database schema migration to head
kubectl exec -it deployment/cdp-backend-deployment -n cdp-production -- alembic upgrade head
```

### Step 2: Apply Kubernetes Manifests
Deploy updated container images with rolling update strategy:

```bash
kubectl apply -f infrastructure/kubernetes/configmap.yaml
kubectl apply -f infrastructure/kubernetes/secrets.yaml
kubectl apply -f infrastructure/kubernetes/backend-deployment.yaml
kubectl apply -f infrastructure/kubernetes/frontend-deployment.yaml
```

### Step 3: Monitor Rollout Status & Health Probes
```bash
kubectl rollout status deployment/cdp-backend-deployment -n cdp-production
kubectl rollout status deployment/cdp-frontend-deployment -n cdp-production
```

### Step 4: Health Check Verification
Verify HTTP 200 response on health and metrics probes:
```bash
curl -f https://api.cdp.enterprise.io/health
curl -f https://api.cdp.enterprise.io/metrics
```

---

## 3. Rollback Procedure

If error rates exceed the 0.05% SLA threshold or latency spikes > 250ms during rollout:

```bash
# Rollback backend deployment immediately
kubectl rollout undo deployment/cdp-backend-deployment -n cdp-production

# Rollback frontend deployment
kubectl rollout undo deployment/cdp-frontend-deployment -n cdp-production
```
