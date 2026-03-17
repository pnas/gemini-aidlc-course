# Application Services - Ideation Portal

## 1. Service Definitions

### 1.1 Idea Lifecycle Service
Handles the state transitions of an innovation idea.
- **Orchestration**: Manages transitions between `DRAFT`, `SUBMITTED`, `UNDER_REVIEW`, and `FINALIZED`.
- **Validation**: Ensures all structured fields are present before submission.

### 1.2 Scoring & Analytics Service
Processes raw scores from panel members into actionable data.
- **Orchestration**: Listens for `Evaluation` submission events to update real-time dashboards.
- **Privacy**: Enforces strict isolation rules so panel members cannot view aggregate data before submitting their own.

### 1.3 Recognition & Outbound Service
Finalizes the evaluation cycle.
- **Orchestration**: Triggered by Admin action. Selects top 3, logs the event, and calls the Webhook integration.

## 2. Service Interactions

1. **Submission Flow**: `IdeaView` -> `IdeaService` -> `Database`.
2. **Evaluation Flow**: `EvaluationView` -> `EvaluationService` -> `ScoringService` -> `HTMX Dashboard Refresh`.
3. **Recognition Flow**: `AdminView` -> `RecognitionService` -> `IntegrationService` -> `External Webhook`.
