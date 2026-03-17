# NFR Requirements Plan - Portal Unit

Please answer the questions below to define the Non-Functional Requirements for the **Ideation Portal**.

## 1. Questions for NFR Assessment

### A. Scalability & Load
**Question:** What is the expected scale for this initial deployment?
A) **Low (Internal Prototype)**: 1-50 users, infrequent submissions.
B) **Medium (Departmental)**: 50-500 users, potential bursts during "innovation challenges".
C) **High (Enterprise)**: 1000+ users, requiring significant horizontal scaling on Cloud Run.

[Answer]: 
C
### B. Security & Data Isolation
**Question:** Given the "Independent Assessment" requirement, how critical is the auditability of evaluations?
A) **Standard**: Store basic submitted_at timestamp.
B) **Audit-Grade**: Log every change to a score with a full history/audit trail.
C) **Enhanced**: Encrypt individual score fields at rest (over and above database encryption).
B
[Answer]: 

### C. Webhook Reliability
**Question:** If the external recognition webhook fails (e.g., target system down), what is the required behavior?
A) **Fire and Forget**: Log the failure and move on.
B) **Retry Policy**: Implement an automated retry mechanism (e.g., exponential backoff) for up to 24 hours.
C) **Manual Intervention**: Notify Admin via the UI to manually re-trigger the recognition.
B
[Answer]: 

### D. Performance Targets
**Question:** What is the acceptable latency for the HTMX-powered leaderboard refresh?
A) **Standard Web**: < 1 second.
B) **High Performance**: < 200ms.
C) **Relaxed**: User-initiated refresh only (no auto-polling).

[Answer]: 
B
---

## 2. NFR Execution Plan
*(AI will execute these steps after your approval)*

- [x] **Define NFR Requirements**: Create `aidlc-docs/construction/portal/nfr-requirements/nfr-requirements.md` covering Performance, Scalability, Security, and Availability.
- [x] **Tech Stack Decisions**: Create `aidlc-docs/construction/portal/nfr-requirements/tech-stack-decisions.md` detailing the choice of Django, PostgreSQL, and Cloud Run configurations.
- [x] **Verify Against Design**: Ensure NFRs are compatible with the Functional Design logic.

---
