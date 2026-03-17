# Unit Test Execution - Ideation Portal

## Run Unit Tests

### 1. Execute All Unit Tests
Using `uv` to run tests in the managed environment:
```bash
uv run python manage.py test portal.tests
```

### 2. Review Test Results
- **Expected**: All tests pass (Models + Services).
- **Current Coverage Target**: >90% for Service Layer.

### 3. Fix Failing Tests
If tests fail:
1. Review output trace.
2. Fix logic in `portal/services/` or `portal/models.py`.
3. Rerun specific test:
   ```bash
   uv run python manage.py test portal.tests.test_services.IdeaServiceTest
   ```
