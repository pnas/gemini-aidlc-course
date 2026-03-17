# Code Generation Plan - Portal Unit

**Status**: 🚧 Draft
**Project Type**: Greenfield (Monolithic Django)
**Code Location**: Workspace Root (`.`)

## Unit Context
- **Function**: Core Ideation Portal application.
- **Dependencies**: Google Cloud Services (Tasks, Secret Manager, Logging, SQL, Memorystore).
- **Domain Entities**: `User`, `Idea`, `Evaluation`, `WebhookLog`.
- **Key Services**: `IdeaService`, `EvaluationService`, `RecognitionService`.

## Generation Steps

### 1. Project Initialization
- [x] **Scaffold Project**: Initialize Django project `ideation_portal` and main app `portal`.
- [x] **Configure Settings**: Setup `settings.py` for Cloud Run (Environ, Database URL, Static Files, Security).
- [x] **Setup Docker**: Create `Dockerfile`, `.dockerignore`, and `docker-compose.yml` (for local dev).

### 2. Domain Layer Implementation
- [x] **Generate Models**: Create `portal/models.py` with `User`, `Idea`, `Evaluation`, and `WebhookLog`.
- [x] **Generate Migrations**: Create initial database migration scripts.
- [x] **Unit Test Models**: Create `portal/tests/test_models.py` to verify schema and constraints.

### 3. Service Layer Implementation
- [x] **Scaffold Services**: Create `portal/services/` directory and `__init__.py`.
- [x] **Implement Idea Service**: Create `portal/services/idea.py` (Draft/Submit logic).
- [x] **Implement Evaluation Service**: Create `portal/services/evaluation.py` (Scoring logic, Independent Assessment check).
- [x] **Implement Recognition Service**: Create `portal/services/recognition.py` (Ranking, Webhook trigger).
- [x] **Unit Test Services**: Create `portal/tests/test_services.py` to verify business rules (e.g., Weighted Average).

### 4. Interface Layer Implementation (Views & Templates)
- [x] **Implement Views**: Create `portal/views.py` (Submission, Dashboard, Leaderboard).
- [x] **Setup Templates**: Create `portal/templates/portal/` with base layout and HTMX partials.
- [x] **Configure URLs**: Create `portal/urls.py` and map main project `urls.py`.
- [x] **Implement Webhook Worker**: RecognitionService handles direct dispatch for prototype.

### 5. Infrastructure & Config
- [x] **Create Procfile**: Define Gunicorn entry point.
- [x] **Generate Requirements**: Create `requirements.txt`.
- [x] **Documentation**: Create `README.md` with local setup and deployment instructions.

---
**Story Traceability**:
- US 1.1, 1.2 -> Idea Service & Views
- US 2.1, 2.2 -> Evaluation Service & Models
- US 3.1 -> Leaderboard Views & Templates
- US 4.1 -> Recognition Service & Cloud Tasks Worker
