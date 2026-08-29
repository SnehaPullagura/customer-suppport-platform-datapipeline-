# Multi-Signal Identity Resolution Engine Specification

## 1. Overview
Identity Resolution is the core intelligence module in the Customer Data Platform responsible for linking disparate user interactions across websites, mobile apps, point-of-sale terminals, CRM leads, and support systems to a single authoritative canonical Customer ID.

---

## 2. Identifier Hierarchy & Matching Strategy

| Identifier Type | Matching Strategy | Confidence Score | Priority |
|---|---|---|---|
| **EMAIL** (Normalized lowercase) | Deterministic Exact | 1.00 (100%) | Tier 1 (Primary) |
| **PHONE** (E.164 Format) | Deterministic Exact | 1.00 (100%) | Tier 1 (Primary) |
| **NATIONAL_ID / TAX_ID** | Deterministic Exact | 1.00 (100%) | Tier 1 (Primary) |
| **CRM_ACCOUNT_ID** | Deterministic Exact | 0.95 (95%) | Tier 2 (Bridge) |
| **DEVICE_ID / MOBILE_UUID** | Deterministic Bridge | 0.90 (90%) | Tier 2 (Bridge) |
| **COOKIE_ID / SESSION_ID** | Probabilistic Session | 0.75 (75%) | Tier 3 (Transient) |
| **NAME + POSTAL CODE** | Probabilistic Fuzzy | 0.70 - 0.85 | Tier 4 (Heuristic) |

---

## 3. Similarity Algorithms

### 3.1 Normalized Levenshtein Distance
Measures edit operations (insertions, deletions, substitutions) normalized between 0.0 and 1.0:

$$\text{Similarity}(s_1, s_2) = 1.0 - \frac{\text{LevenshteinDistance}(s_1, s_2)}{\max(\text{len}(s_1), \text{len}(s_2))}$$

### 3.2 Jaro-Winkler Metric
Optimized for short strings like names and email prefixes by applying a prefix bonus:

$$\text{JW}(s_1, s_2) = \text{Jaro}(s_1, s_2) + (l \cdot p \cdot (1 - \text{Jaro}(s_1, s_2)))$$

where $l$ is the length of common prefix (up to 4) and $p = 0.1$ is the standard scaling factor.

### 3.3 Soundex Phonetic Encoder
Indexes names based on English phonetic pronunciation, encoding characters into 4-character phonetic keys (e.g. `Smith` -> `S530`, `Smythe` -> `S530`).

---

## 4. Graph Clustering & Merge Lifecycle

```
[ Ingest Node: email=sarah@cyberdyne.com ] ----\
                                                +---> [ Connected Component ] ---> [ Canonical Profile: cust_100001 ]
[ Ingest Node: cookie_id=anon_77881122 ] -------/
```

When a bridge identifier connects two previously separate identity clusters:
1. The **NetworkX Connected Components** algorithm detects the graph union.
2. The oldest canonical profile centroid is preserved as the surviving master record.
3. Secondary profile identifiers, attributes, and purchase histories are merged.
4. An immutable **Merge Audit Log** is recorded with pre-merge graph snapshots.
