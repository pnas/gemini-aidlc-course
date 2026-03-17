# Functional Design Plan - Portal Unit

Please answer the questions below to define the detailed business logic for the **Ideation Portal**.

## 1. Questions for Functional Design

### A. Scoring Algorithm
**Question:** How should the final score for an idea be calculated?
A) **Simple Average**: Mean of all evaluations received (e.g., (Sum of all metric scores) / (Total number of evaluations)).
B) **Weighted Average**: Different weights for metrics (e.g., Impact = 50%, Innovation = 30%, Feasibility = 20%).
C) **Minimum Threshold**: Idea must receive a minimum number of evaluations (e.g., at least 3) before it appears on the leaderboard.

[Answer]: 
B
### B. Independent Assessment Rule
**Question:** To ensure "Independent Assessment", what should happen if a Panel Member tries to access the leaderboard while they have pending evaluations?
A) **Restrict Access**: Prevent them from seeing the leaderboard entirely until they submit their scores for all assigned ideas.
B) **Hide Current Scores**: They can see the leaderboard, but the specific ideas they are currently evaluating are hidden or "grayed out".
C) **Trust-based**: No restriction, just rely on instructions (Not recommended based on requirements).

[Answer]: 
A
### C. Webhook Payload & Trigger
**Question:** What information should be included in the recognition webhook sent to external systems?
A) **Minimal**: Just Title, Submitter Name, and Final Score.
B) **Full**: Title, Submitter Name, Category, Score Breakdown (Feasibility/Impact/Innovation), and Link to the idea.
C) **Custom**: (Please specify any specific fields)

[Answer]: 
B
---

## 2. Functional Design Execution Plan
*(AI will execute these steps after your approval)*

- [x] **Define Domain Entities**: Create `aidlc-docs/construction/portal/functional-design/domain-entities.md` detailing fields for Idea, Evaluation, and User.
- [x] **Define Business Rules**: Create `aidlc-docs/construction/portal/functional-design/business-rules.md` for scoring, validation, and access rules.
- [x] **Define Business Logic Model**: Create `aidlc-docs/construction/portal/functional-design/business-logic-model.md` for workflows (Submission -> Review -> Recognition).
- [x] **Verify Logic**: Ensure all user stories and requirements are covered by the detailed design.

---
