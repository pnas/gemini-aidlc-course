# Component Dependencies - Ideation Portal

## 1. Dependency Matrix

| Component | Depends On | Communication Pattern |
| :--- | :--- | :--- |
| **Portal Views** | Idea Service, Evaluation Service | Sync (Method Call) |
| **Idea Service** | portal.Models | Sync (ORM) |
| **Evaluation Service** | portal.Models, Idea Service | Sync (ORM/Method Call) |
| **Recognition Service**| Evaluation Service, Integration Service | Sync (Orchestration) |
| **Integration Service**| External API | Async/Sync (HTTP POST) |
| **Dashboard (UI)** | portal.Views | Async (HTMX Polling/Triggers) |

## 2. High-Level Data Flow

### 2.1 Idea to Recognition Flow
```
[Employee] --(Submit Idea)--> [Idea Service] --(Store)--> [Database]
                                   |
[Admin] <--(Notify List)-- [Idea Service]
    |
[Admin] --(Assign)--> [Evaluation Service]
                                   |
[Panel Member] --(Score Idea)--> [Evaluation Service] --(Update)--> [Aggregated Scores]
                                                                        |
[Dashboard/Leaderboard] <--(HTMX Update)-- [Scoring Service] -----------|
                                                                        |
[Admin] --(Finalize)--> [Recognition Service] --(POST)--> [External Webhook]
```

## 3. Communication Patterns
- **Internal**: Direct method calls within the Django process (Service Layer).
- **Frontend-Backend**: Request/Response for page loads; **HTMX** for partial page updates (Dashboards).
- **Outbound**: REST/Webhook for external recognition events.
