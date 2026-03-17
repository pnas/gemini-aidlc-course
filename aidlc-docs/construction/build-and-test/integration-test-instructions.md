# Integration Test Instructions - Ideation Portal

## Purpose
Verify end-to-end flows using Django's Test Client and RequestFactory.

## Test Scenarios

### Scenario 1: Submission Flow
- **Description**: User logs in, submits an idea, and is redirected to dashboard.
- **Setup**: Create test user, login.
- **Steps**: POST to `/idea/new/`.
- **Expected**: HTTP 302, Idea created in DB with status SUBMITTED.

### Scenario 2: Evaluation Flow
- **Description**: Panel member submits score, Leaderboard updates.
- **Setup**: Create idea, assign panel member.
- **Steps**: POST to `/idea/<id>/evaluate/`.
- **Expected**: Evaluation saved, Idea final_score updated.

## Run Integration Tests
(Currently integrated into `portal.tests` suite)
```bash
uv run python manage.py test portal.tests
```
