# NFR Requirements - Portal Unit

## 1. Scalability & Performance
- **Scalability (Target: High/Enterprise)**:
    - Support for **1000+ concurrent users**.
    - Architecture must be **stateless** to leverage Cloud Run horizontal auto-scaling.
    - Database connection pooling is required to handle high concurrency.
- **Performance (Target: High Performance)**:
    - HTMX/Leaderboard refresh latency: **< 200ms** (95th percentile).
    - Page load time (first paint): **< 1.5s**.
    - Scoring aggregation logic must be optimized with appropriate database indexing.

## 2. Security & Compliance
- **Authentication**: Secure Django-based session management with CSRF protection.
- **Authorization (RBAC)**: Strict enforcement of roles (Employee, Panel Member, Admin).
- **Auditability (Target: Audit-Grade)**:
    - Full history tracking for all evaluation score changes (who, what, when, old value, new value).
    - Log all recognition webhook triggers and their outcomes.
- **Data Isolation**: Ensure evaluators cannot access aggregate scoring data or other evaluators' comments until their own evaluation is submitted (enforced at service layer).

## 3. Availability & Reliability
- **Uptime**: Target **99.9% availability** via Cloud Run multi-instance deployment.
- **Reliability (Webhook Retry Policy)**:
    - Outbound recognition webhooks must implement **exponential backoff**.
    - Maximum retry duration: **24 hours**.
    - Failed webhooks must be surfaced to Admins via the management interface.

## 4. Maintainability & Operations
- **Logging**: Structured JSON logging for integration with Cloud Logging.
- **Monitoring**: Integration with Cloud Monitoring for request latency, error rates, and instance health.
- **Testability**: Unit test coverage for scoring algorithms (>90%) and integration tests for webhook retry logic.
