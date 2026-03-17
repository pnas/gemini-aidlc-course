# Business Logic Model - Portal Unit

## 1. Idea Lifecycle Workflow
```mermaid
stateDiagram-v2
    [*] --> DRAFT : User Creates Idea
    DRAFT --> DRAFT : User Saves
    DRAFT --> SUBMITTED : User Submits (BR-SUB-01)
    SUBMITTED --> UNDER_REVIEW : Admin Assigns Panel
    UNDER_REVIEW --> UNDER_REVIEW : Panel Member Scores
    UNDER_REVIEW --> EVALUATED : All Assigned Panelists Completed
    EVALUATED --> RECOGNIZED : Admin Triggers Recognition (BR-REC-01)
```

## 2. Evaluation Logic Flow
1. **Panel Member** opens an Idea assigned to them.
2. System checks **BR-AUTH-01** (Restrict results if pending).
3. Evaluator submits scores for 3 metrics.
4. **Scoring Service** executes **BR-SCORE-01** to update the Idea's temporary aggregate.
5. **HTMX Trigger** refreshes the Admin-only dashboard with the new average.

## 3. Recognition Logic Flow
1. **Admin** views the Top 3 list on the private dashboard.
2. Admin clicks "Finalize & Recognize".
3. **Recognition Service**:
    - Updates status to `RECOGNIZED`.
    - Generates Payload per **BR-INT-01**.
    - Dispatches to **Integration Service**.
    - Logs outcome in `WebhookLog`.
