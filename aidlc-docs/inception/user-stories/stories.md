# User Stories - Ideation Portal

## Epic 1: Idea Submission
### US 1.1: Structured Idea Creation
**As an** Employee, **I want to** fill out a structured form for my idea, **so that** I provide all necessary information for evaluation.
- **Acceptance Criteria**:
    - **Given** I am logged in as an Employee, **when** I navigate to "New Idea", **then** I should see fields for Title, Description, Category, and Expected Impact.
    - **Given** I have missed a required field, **when** I click "Submit", **then** the system should display a validation error.

### US 1.2: Draft Saving
**As an** Employee, **I want to** save my idea as a draft, **so that** I can complete it at a later time without losing my progress.
- **Acceptance Criteria**:
    - **Given** I am filling out a new idea, **when** I click "Save Draft", **then** my current progress should be stored and marked as "Draft".
    - **Given** I have a draft, **when** I view my "My Submissions" page, **then** I should see the option to edit and submit it.

## Epic 2: Idea Evaluation
### US 2.1: Multi-Dimensional Scoring
**As a** Panel Member, **I want to** score an idea across multiple specific metrics, **so that** the evaluation is comprehensive and quantifiable.
- **Acceptance Criteria**:
    - **Given** I am reviewing an assigned idea, **when** I enter scores for Feasibility, Impact, and Innovation (1-10 scale), **then** the system should validate the numeric input.
    - **Given** I have finished my review, **when** I click "Submit Evaluation", **then** my scores should be locked and stored.

### US 2.2: Independent Assessment
**As a** Panel Member, **I want to** evaluate ideas without seeing other panel members' scores, **so that** my assessment remains unbiased.
- **Acceptance Criteria**:
    - **Given** an idea is being evaluated by multiple people, **when** I am in the evaluation interface, **then** I should not see any scores or feedback from other panel members.

## Epic 3: Dashboards & Analytics
### US 3.1: Real-time Leaderboard
**As an** Employee, **I want to** view a leaderboard of the highest-scoring ideas, **so that** I can see which innovations are currently leading the organization.
- **Acceptance Criteria**:
    - **Given** several ideas have been evaluated, **when** I view the "Leaderboard", **then** I should see a list of ideas ranked by their aggregated average score in real-time.

### US 3.2: Multi-Dimensional Comparative View
**As an** Admin, **I want to** view a comparative analysis of top ideas across different metrics, **so that** I can identify ideas that excel in specific areas like Innovation.
- **Acceptance Criteria**:
    - **Given** evaluations are complete, **when** I view "Analytics", **then** I should see a chart or table comparing the top ideas across Feasibility vs Innovation.

## Epic 4: Recognition & Administration
### US 4.1: Recognition Webhook
**As an** Automation System, **I want to** trigger a webhook for the top three ideas, **so that** their success is broadcast to external platforms.
- **Acceptance Criteria**:
    - **Given** the Admin has finalized the recognition cycle, **when** the top 3 ideas are determined, **then** the system should send a POST request with idea details to the configured external webhook URL.

### US 4.2: User & Role Management
**As an** Admin, **I want to** assign users to roles and panel members to specific ideas, **so that** the process is properly governed.
- **Acceptance Criteria**:
    - **Given** I am in the "Management" panel, **when** I assign a user to the "Panel Member" role, **then** they should gain access to the evaluation interface.
