# Requirements Document - Ideation Portal

## 1. Intent Analysis Summary
- **User Request**: A digital platform for employee idea submission, evaluation by panels, and recognition of top performers.
- **Request Type**: New Project
- **Initial Scope Estimate**: Multiple Components (Web UI, Backend API, Database, Auth, Webhook Integration)
- **Initial Complexity Estimate**: Standard

## 2. Project Overview
The **Ideation Portal** fosters innovation by providing a transparent workflow for submitting, evaluating, and rewarding innovative ideas. It caters to three primary personas: Employees (Submitters), Panel Members (Evaluators), and Admins (Managers).

## 3. Functional Requirements

### 3.1 Submission Interface
- **Idea Input**: Structured fields for Title, Description, Category, and expected Impact.
- **Draft Functionality**: Users can save progress and resume later before final submission.
- **Media Support**: Ability to attach supporting documents or images (as per initial description "structured fields").

### 3.2 Evaluation Framework
- **Metrics**: Quantitative scoring on three dimensions:
    - **Feasibility** (1-10)
    - **Impact** (1-10)
    - **Innovation** (1-10)
- **Independent Assessment**: Panel members review and score ideas without seeing other panel members' scores during the process.

### 3.3 Access Control & Roles
- **Employee**: Can submit ideas, view their own drafts/submissions, and view the public leaderboard.
- **Panel Member**: Can review and score assigned ideas across multiple dimensions.
- **Admin**: Can manage users, assign panel members to ideas, oversee the evaluation process, and trigger recognition.
- **Security**: Email/Password authentication with role-based access control (RBAC).

### 3.4 Dashboards & Analytics
- **Real-time Leaderboard**: Aggregated scores displayed for all submitted ideas.
- **Aggregated Scoring**: Calculate average or weighted scores from panel assessments.
- **Multi-dimensional Analysis**: Comparison views showing how ideas perform across different criteria (e.g., High Innovation but Low Feasibility).
- **Top Performers**: Highlighting the top-scoring ideas for easy identification.

### 3.5 Recognition System
- **Reward Trigger**: Formal acknowledgement of the three highest-scoring ideas.
- **External Integration**: Trigger an external webhook (e.g., to Slack, Teams, or an HR system) when a recognition event is finalized.

## 4. Non-Functional Requirements

### 4.1 Technology Stack
- **Backend/Frontend**: Full Python (Django) - utilizing Django's built-in Admin, Auth, and templating system for a cohesive full-stack experience.
- **Database**: PostgreSQL (preferred for Cloud Run) or SQLite for initial prototype.
- **Architecture**: Monolithic web application with standard MVC/MVT pattern.

### 4.2 Deployment & Infrastructure
- **Target**: Google Cloud Run.
- **Containerization**: Application must be Dockerized.
- **Scalability**: Stateless backend design to support Cloud Run's auto-scaling.

### 4.3 Security
- **Authentication**: Secure password hashing (Django default) and session-based authentication.
- **Permissions**: Strict isolation of evaluation data (Panel Members should not see each other's scores before aggregation).

## 5. User Scenarios
- **Scenario A**: An employee submits a draft on Monday, finishes and submits it on Wednesday.
- **Scenario B**: Three panel members score an idea independently; the system aggregates the results for the dashboard.
- **Scenario C**: Admin closes a submission cycle, and the system triggers a webhook for the top 3 ideas.
