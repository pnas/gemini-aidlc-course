# Application Components - Ideation Portal

## 1. Project Structure
The application follows a monolithic Django structure with a service layer for orchestration.

## 2. Core Components (Django Apps)

### 2.1 Portal App (`portal`)
- **Purpose**: Main application container housing models, views, and templates.
- **Responsibilities**:
  - **Models**: Defines `User`, `Idea`, `Evaluation`, and `WebhookLog`.
  - **Views**: Handles request/response cycle for submissions, reviews, and dashboards.
  - **Templates**: UI rendering using Django templates enhanced with **HTMX**.
  - **Forms**: Validation for idea submission and evaluation input.

## 3. Orchestration Layer (Services)

### 3.1 Idea Service (`portal.services.idea`)
- **Responsibility**: Manages the lifecycle of ideas (Draft -> Submitted -> Evaluated).
- **Key Interface**: `create_idea`, `update_idea`, `transition_status`.

### 3.2 Evaluation Service (`portal.services.evaluation`)
- **Responsibility**: Orchestrates the independent scoring process and aggregation.
- **Key Interface**: `submit_evaluation`, `calculate_final_score`.

### 3.3 Recognition Service (`portal.services.recognition`)
- **Responsibility**: Handles the selection of top performers and external notification.
- **Key Interface**: `get_top_performers`, `trigger_recognition_webhook`.

## 4. Cross-Cutting Concerns

### 4.1 Authentication Component (Django Contrib Auth)
- **Responsibility**: Handles RBAC, secure login, and session management.

### 4.2 Integration Component (`portal.integrations`)
- **Responsibility**: Encapsulates the HTTP logic for triggering the external webhook.
