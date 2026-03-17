# Deployment Architecture - Portal Unit

## 1. Network Topology

```mermaid
flowchart TD
    User([Public User]) -- HTTPS --> GCLB[Global External Load Balancer]
    GCLB --> CloudRun[Cloud Run - Django App]
    
    subgraph VPC_Network [Google Cloud VPC]
        VPCConnector[Serverless VPC Access Connector]
        CloudSQL[(Cloud SQL - PostgreSQL HA)]
        Redis[(Memorystore - Redis)]
    end
    
    CloudRun -- VPC Egress --> VPCConnector
    VPCConnector --> CloudSQL
    VPCConnector --> Redis
    
    CloudRun -- Publishes --> CloudTasks[Cloud Tasks]
    CloudTasks -- Retries/POST --> CloudRun
```

## 2. Configuration & Secrets
- **Environment Variables**: Non-sensitive configs (e.g., `DEBUG=False`, `ALLOWED_HOSTS`).
- **Secret Mounting**: 
    - `DATABASE_URL` -> Mounted from Secret Manager.
    - `REDIS_URL` -> Mounted from Secret Manager.
    - `WEBHOOK_SECRET` -> Mounted from Secret Manager.

## 3. Scaling & Resource Limits
- **Min Instances**: 1 (to avoid cold starts for the leaderboard).
- **Max Instances**: 10 (auto-scaling based on CPU utilization).
- **Concurrency**: 80 requests per instance.
- **CPU Allocation**: Always allocated (recommended for real-time dashboards).
