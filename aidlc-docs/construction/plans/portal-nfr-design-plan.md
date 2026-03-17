# NFR Design Plan - Portal Unit

Please answer the questions below to define the specific design patterns for the **Ideation Portal**.

## 1. Questions for NFR Design

### A. Audit Log Implementation
**Question:** For the "Audit-Grade" tracking of evaluation scores, which pattern should we use?
A) **Shadow Tables**: Use a library like `django-simple-history` to create a mirror table for every model change. Allows easy in-app display of history.
B) **Structured Logging**: Log JSON events to stdout (Google Cloud Logging). Cheaper storage, but requires log analysis tools to reconstruct history.

[Answer]: 
B
### B. Webhook Retry Mechanism
**Question:** To handle the 24-hour exponential backoff for webhooks in a serverless (Cloud Run) environment, which component is preferred?
A) **Cloud Tasks**: Offload the task to Google Cloud Tasks. It natively handles retries, backoff, and timeouts, keeping the web server stateless.
B) **DB-Backed Queue**: Use a library like `Django Q2` with the database as the broker. Simpler setup (no extra GCP service config), but adds load to the DB.

[Answer]: 
A
### C. Performance Optimization (Leaderboard)
**Question:** To achieve sub-200ms leaderboard rendering, what is the caching strategy?
A) **Database Indexing Only**: Rely on efficient SQL queries and indexes. Simplest for MVP, likely sufficient for <10k records.
B) **Application Caching**: Implement low-level caching (Redis/LocMem) for the calculated leaderboard data. Adds complexity (cache invalidation).

[Answer]: 
B
---

## 2. NFR Design Execution Plan
*(AI will execute these steps after your approval)*

- [x] **Define Design Patterns**: Create `aidlc-docs/construction/portal/nfr-design/nfr-design-patterns.md` detailing the Audit Proxy, Asynchronous Task Queue, and Caching patterns.
- [x] **Map Logical Components**: Create `aidlc-docs/construction/portal/nfr-design/logical-components.md` showing the interaction between Django, Cloud Tasks/Queue, and the Audit Store.
- [x] **Verify Architecture**: Ensure the patterns fit the Cloud Run stateless constraint.

---
