# Tech Stack Decisions - Portal Unit

## 1. Core Application Stack
- **Framework**: **Django 5.x** (Python 3.12+). Chosen for robust ORM, built-in Auth/Admin, and mature ecosystem.
- **Frontend Enhancement**: **HTMX** for dynamic UI components (leaderboards, live scoring updates) and **Tailwind CSS** or **Bootstrap** for responsive styling.
- **Database**: **PostgreSQL** (Managed via Google Cloud SQL). Required for robustness, transaction support, and scalability.

## 2. Infrastructure & Deployment
- **Platform**: **Google Cloud Run**. Chosen for serverless scalability, container native deployment, and pay-as-you-go cost model.
- **Containerization**: **Docker**.
- **Web Server**: **Gunicorn** with **Uvicorn** workers (if async features are used) or standard sync workers for monolithic consistency.

## 3. Specialized Libraries & Tools
- **Auditing**: `django-simple-history` or custom middleware/signal-based logging to meet "Audit-Grade" requirements.
- **Background Tasks**: `Django Q2` or `Celery` (with Redis) for handling the **Exponential Backoff** retry logic for webhooks.
- **HTMX Integration**: `django-htmx` to simplify request handling in views.

## 4. Integration Logic
- **HTTP Client**: `httpx` or `requests` for webhook dispatches.
- **Score Calculation**: Service layer implementation using Django aggregation (`Avg`, `Sum`) and specialized weighting functions.
