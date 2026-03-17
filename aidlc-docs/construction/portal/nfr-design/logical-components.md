# Logical Components - Portal Unit

## 1. System Component Map

| Component | Responsibility | Technology |
| :--- | :--- | :--- |
| **Web Server** | Request handling & HTMX rendering | Django (Cloud Run) |
| **Primary DB** | State & Relation storage | PostgreSQL (Cloud SQL) |
| **Audit Store** | Compliance & History | Google Cloud Logging |
| **Task Queue** | Webhook Retry Management | Google Cloud Tasks |
| **Cache Store** | Leaderboard Performance | Redis (Memorystore) |

## 2. Interaction Diagram (NFR focused)

```mermaid
flowchart LR
    User([User]) --> Portal[Django Web Server]
    Portal --> DB[(PostgreSQL)]
    
    subgraph Logging_Subsystem
        Portal -- JSON Logs --> Stdout[Stdout]
        Stdout --> CloudLogging[Google Cloud Logging]
    end
    
    subgraph Async_Subsystem
        Portal -- Push Task --> CloudTasks[Google Cloud Tasks]
        CloudTasks -- POST Worker --> Portal
    end
    
    subgraph Cache_Subsystem
        Portal -- Get/Set --> Redis[(Redis)]
    end
```

## 3. Data Integrity & Resilience
- **Database**: Enforced via foreign key constraints and transaction atomicity.
- **Webhook Logs**: Dual logging in `Stdout` and `WebhookLog` (DB) for easy Admin visibility + persistent audit.
- **Secret Management**: All API keys and Webhook secrets are managed via **Secret Manager**, injected as environment variables to Cloud Run.
