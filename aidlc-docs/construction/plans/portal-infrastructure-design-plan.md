# Infrastructure Design Plan - Portal Unit

Please answer the questions below to finalize the infrastructure mapping for the **Ideation Portal** on Google Cloud Platform.

## 1. Questions for Infrastructure Design

### A. Database Tier (Cloud SQL)
**Question:** Given the 1000+ user target, what tier of PostgreSQL is preferred?
A) **Standard (Shared Core)**: `db-f1-micro` or `db-g1-small`. Good for costs, but might struggle with high concurrency.
B) **High Availability (Dedicated)**: `db-custom-2-7680` (2 vCPUs, 7.5 GB RAM) with High Availability (Failover) enabled. Recommended for production enterprise apps.

[Answer]: 
B
### B. Networking & Connectivity
**Question:** How should Cloud Run connect to the private instances of Cloud SQL and Redis (Memorystore)?
A) **Direct VPC Egress**: Use a Serverless VPC Access connector to route traffic into your VPC. (Standard for secure private IP communication).
B) **Public IP (Authorized Networks)**: Use public IPs with SSL and restricted IP ranges. (Simpler setup, but less secure for databases).

[Answer]: 
A
### C. Secret Management
**Question:** How should we handle sensitive configuration (DB passwords, Webhook secrets)?
A) **Environment Variables (Cloud Run console)**: Directly entered in the console. (Simple).
B) **Secret Manager (Recommended)**: Secrets stored in GCP Secret Manager and mounted as environment variables in Cloud Run. (More secure/auditable).

[Answer]: 
B
---

## 2. Infrastructure Design Execution Plan
*(AI will execute these steps after your approval)*

- [x] **Define Infrastructure Services**: Create `aidlc-docs/construction/portal/infrastructure-design/infrastructure-design.md` mapping logical components to GCP services (Cloud Run, Cloud SQL, Memorystore, Cloud Tasks).
- [x] **Map Deployment Architecture**: Create `aidlc-docs/construction/portal/infrastructure-design/deployment-architecture.md` detailing the networking, secret mounting, and scaling parameters.
- [x] **Verify Connectivity**: Ensure the chosen networking approach supports the connection between Cloud Run and Redis.

---
