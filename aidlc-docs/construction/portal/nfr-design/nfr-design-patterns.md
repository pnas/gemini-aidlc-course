# NFR Design Patterns - Portal Unit

## 1. Audit Strategy: Structured Event Logging
- **Pattern**: Event Sourcing Lite (Audit Log).
- **Implementation**: 
    - Utilize Django signals (`post_save`) to capture changes to `Evaluation` scores.
    - Format changes as structured JSON objects.
    - Dispatch to `stdout` for ingestion by **Google Cloud Logging**.
- **Benefits**: Decouples audit storage from the primary database, ensuring high performance and meeting enterprise compliance without bloat.

## 2. Resilience Pattern: Asynchronous Task Offloading
- **Pattern**: Task Queue with Dedicated Handler.
- **Implementation**: 
    - Integrate with **Google Cloud Tasks**.
    - When an idea is recognized, the `RecognitionService` creates a task in a Cloud Task Queue.
    - Cloud Tasks handles the **Exponential Backoff** and retries for 24 hours.
    - The portal exposes a private `/webhooks/worker/` endpoint for Cloud Tasks to trigger.
- **Benefits**: Ensures the web server remains stateless and responsive while guaranteeing webhook delivery.

## 3. Performance Pattern: Cache-Aside (Leaderboard)
- **Pattern**: Cache-Aside with TTL & Event-driven Invalidation.
- **Implementation**: 
    - Use **Redis** (Cloud Memorystore) as the cache provider.
    - Leaderboard data is cached for 5 minutes (TTL).
    - **Invalidation**: When a new `Evaluation` is submitted, the specific cache key for that category's leaderboard is invalidated.
- **Benefits**: Guarantees sub-200ms response times for the HTMX dashboard by serving pre-calculated aggregates from memory.

## 4. Security Pattern: Permission Proxy (RBAC)
- **Pattern**: Proxy-based Authorization.
- **Implementation**:
    - Custom Django Decorators/Mixins that check both role (`PANEL_MEMBER`) and state (pending reviews).
    - Prevents "Sneak Peeks" at aggregated data before independent work is finished.
