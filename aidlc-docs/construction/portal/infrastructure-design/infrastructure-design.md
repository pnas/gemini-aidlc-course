# Infrastructure Services - Portal Unit

## 1. GCP Service Mapping

| Logical Component | GCP Service | Tier/Specification |
| :--- | :--- | :--- |
| **Web Server** | **Cloud Run** | First Generation, 2 vCPUs, 2GB RAM. |
| **Relational DB** | **Cloud SQL** | PostgreSQL 15, `db-custom-2-7680` (High Availability). |
| **Cache Store** | **Memorystore** | Redis (Basic Tier, 1GB). |
| **Task Queue** | **Cloud Tasks** | Standard Queue (Targeted to Cloud Run Worker). |
| **Audit Logs** | **Cloud Logging** | Default Logs Router (Ingesting from Stdout). |
| **Secret Store** | **Secret Manager** | Encrypted secrets for DB, Redis, and Webhooks. |

## 2. Shared Infrastructure Components
- **VPC Network**: Custom VPC with Private Google Access.
- **VPC Connector**: Serverless VPC Access connector (e.g., `/28` range) to enable Cloud Run to reach Private IPs of SQL and Redis.
- **Identity & Access**: Service Account with `roles/run.invoker`, `roles/cloudsql.client`, and `roles/secretmanager.secretAccessor`.
