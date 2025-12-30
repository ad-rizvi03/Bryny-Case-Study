# Quick Start Guide - WorkFlow Pro Test Automation

## What You Have

A complete, production-ready test automation framework with:
- **Part 1**: Fixed flaky login tests with proper waits
- **Part 2**: Framework design with core classes and utilities
- **Part 3**: API + UI integration tests with tenant isolation validation

## Quick Setup (5 minutes)

### Step 1: Navigate to Project
```bash
cd c:\Users\S M ADNAN RIZVI\Desktop\Bynry\test-automation
```

### Step 2: Create Virtual Environment
```bash
python -m venv venv
.\venv\Scripts\activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
playwright install chromium
```

### Step 4: Configure Environment
```bash
# Copy example config
copy .env.example .env

# Edit .env with your values
notepad .env
```

Required values:
- `WF_API_TOKEN`: Your API authentication token
- `WF_EMAIL_ADMIN`: Admin email for Company1
- `WF_EMAIL_ADMIN_C2`: Admin email for Company2
- `WF_PASSWORD`: Test password

### Step 5: Run Tests
```bash
# Run all tests
pytest tests/ -v

# Run just Part 1 (fixed login tests)
pytest tests/ui/web/auth/ -v

# Run just Part 3 (integration tests)
pytest tests/integration/ -v
```

## Project Structure

```
test-automation/
├── tests/
│   ├── ui/web/auth/test_login_fixed.py      ← Part 1: Fixed Tests
│   └── integration/test_project_creation_flow.py  ← Part 3: Integration Tests
├── core/
│   ├── api/api_client.py                    ← Part 2: API Client
│   └── ui/page_object.py                    ← Part 2: Page Objects
├── fixtures/                                ← Part 2: Fixtures
├── data/factories/                          ← Part 2: Data Generation
├── utils/                                   ← Part 2: Utilities
└── README.md                                ← Full Documentation
```

## What Each File Does

### Part 1: Fixed Flaky Tests
**`tests/ui/web/auth/test_login_fixed.py`**
- `test_user_login`: Tests login with proper waits
- `test_multi_tenant_access`: Tests data isolation
- `test_login_with_slow_network`: Tests slow CI environments

Improvements:
- ✓ Uses `expect()` for auto-waits instead of hardcoded pauses
- ✓ Waits for network idle before assertions
- ✓ Handles 2FA flows
- ✓ Proper test isolation

### Part 2: Framework Design
**`core/api/api_client.py`**
- Base HTTP client for API testing
- Handles authentication and tenant headers
- Auto-retries on 5xx errors

**`core/ui/page_object.py`**
- Base class for all page objects
- Common methods: navigate, wait_for_element, fill_input, get_text
- Centralized timeout management

**`fixtures/*.py`**
- Pytest fixtures for setup/teardown
- API client fixtures (company1, company2)
- UI page fixtures
- Data factory fixtures with auto-cleanup

**`data/factories/project_factory.py`**
- Creates test projects via API
- Tracks created projects for cleanup
- Ensures no test pollution

**`utils/*.py`**
- `logger.py`: Structured logging
- `retries.py`: Retry decorator for flaky operations
- `waits.py`: Custom wait conditions

### Part 3: Integration Tests
**`tests/integration/test_project_creation_flow.py`**

Test scenarios:
1. Create project via API → Verify in web UI
2. Create complex project with multiple properties
3. Verify tenant isolation (Company1 can't see Company2 data)
4. Handle slow networks with increased timeouts
5. Create multiple projects and verify all display

## Common Commands

```bash
# Run all tests
pytest tests/ -v

# Run with output visible
pytest tests/ -v -s

# Run specific test class
pytest tests/integration/test_project_creation_flow.py::TestProjectCreationFlow -v

# Run specific test method
pytest tests/integration/test_project_creation_flow.py::TestProjectCreationFlow::test_project_creation_api_to_web_ui -v

# Run by marker (tag)
pytest -m integration -v
pytest -m web -v
pytest -m multi_tenant -v

# Stop on first failure
pytest tests/ -x

# Run last failed
pytest --lf

# Generate HTML report
pytest tests/ --html=reports/report.html
```

## Troubleshooting

### ImportError: No module named 'pytest'
```bash
pip install -r requirements.txt
```

### Browser not found
```bash
playwright install chromium
```

### Connection refused to API
- Check `WF_API_BASE` in `.env` is correct
- Verify `WF_API_TOKEN` is valid
- Check firewall/VPN

### 401 Unauthorized
- Verify `WF_API_TOKEN` is current
- Check token hasn't expired
- Ensure token has access to required tenants

### Test timeout
- Increase `WF_TIMEOUT` in `.env` (in milliseconds)
- Check network connectivity
- Look for server errors in logs

### Screenshot failures
- Check `reports/failures/` directory for failure screenshots
- These help debug what went wrong

## Next Steps

1. **Update `.env`** with your actual credentials
2. **Run Part 1 tests** to verify login flow works
3. **Run Part 3 tests** to verify API + UI integration
4. **Add your own tests** by copying the page object pattern
5. **Integrate with CI/CD** using environment variables

## Key Concepts

### Page Objects
Encapsulate UI interaction in page classes:
```python
page_obj = LoginPage(page, tenant="company1")
page_obj.login(email, password)
```

### Fixtures
Setup/teardown with automatic cleanup:
```python
def test_something(page, project_factory_c1):
    project = project_factory_c1.create_project()  # Auto-cleanup after test
```

### API Client
Consistent API interaction:
```python
client = ApiClient(tenant="company1", token="xxx")
project = client.post("/api/v1/projects", data)
client.delete(f"/api/v1/projects/{id}")
```

### Retry Logic
Handle flaky operations:
```python
@retry(max_attempts=3, backoff=1.5)
def test_flaky_operation():
    # Retries up to 3 times on failure
```

## Support

If you encounter issues:

1. **Check logs**: `test_execution.log`
2. **View screenshots**: `reports/failures/`
3. **Read README.md**: Full documentation
4. **Verify `.env`**: Correct credentials set
5. **Test connectivity**: Can you reach the API?

## What's Included

✓ Complete test automation framework
✓ Fixed flaky test examples
✓ Page object pattern
✓ API client with tenant support
✓ Integration tests with cleanup
✓ Pytest fixtures and markers
✓ Retry logic for flaky operations
✓ Structured logging
✓ Test data factories
✓ Multi-tenant support
✓ 2FA handling
✓ Screenshot on failure
✓ Comprehensive documentation

Happy testing! 🚀
