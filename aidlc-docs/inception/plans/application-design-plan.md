# Application Design Plan

Please answer the questions below to guide the high-level architecture of the **Ideation Portal**.

## 1. Questions for Application Design

### A. Component Organization (Django Apps)
**Question:** How should we organize the Django applications within the project?
A) **Single App (Monolithic)**: Put everything (Users, Ideas, Evaluations) in one `portal` app. Simpler for a prototype.
B) **Modular Apps**: Separate into `accounts` (users), `ideas` (submissions), and `evaluations` (scoring). Better for maintainability.

[Answer]: 
A
### B. Business Logic Placement
**Question:** Where should the scoring aggregation and webhook logic reside?
A) **Models**: Business logic inside Django models (Fat Models). Standard Django practice for simpler logic.
B) **Service Layer**: Dedicated `services.py` modules to handle complex orchestration (e.g., aggregating scores and then triggering webhooks). Better for testability and separation of concerns.

[Answer]: 
B
### C. Frontend Strategy
**Question:** Since we are using Full Python (Django), how dynamic should the leaderboard and dashboards be?
A) **Standard Templates**: Server-side rendering (SSR) with full page refreshes.
B) **HTMX/Alpine.js**: Enhance templates with small amounts of JS for "real-time" feel without a full SPA (Single Page App) framework.
B
[Answer]: 

---

## 2. Design Execution Plan
*(AI will execute these steps after your approval)*

- [x] **Define Components**: Create `aidlc-docs/inception/application-design/components.md` identifying the main Django apps/modules and their responsibilities.
- [x] **Map Component Methods**: Create `aidlc-docs/inception/application-design/component-methods.md` listing high-level method signatures (e.g., `submit_idea`, `calculate_final_score`).
- [x] **Define Services**: Create `aidlc-docs/inception/application-design/services.md` for orchestration logic (Scoring, Webhook Triggering).
- [x] **Map Dependencies**: Create `aidlc-docs/inception/application-design/component-dependency.md` showing how Apps and Services interact.
- [x] **Validate Design**: Ensure consistency with the approved requirements and user stories.

---
