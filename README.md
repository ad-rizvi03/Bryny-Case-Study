# WorkFlow Pro - B2B SaaS Test Automation Framework

Complete test automation framework for WorkFlow Pro, a B2B project management SaaS platform supporting multi-tenant environments, web browsers, and mobile devices.

## Project Structure

```
test-automation/
├── tests/                          # Test suites
│   ├── api/                        # API tests
│   ├── ui/
│   │   ├── web/
│   │   │   ├── pages/              # Page objects
│   │   │   ├── auth/               # Auth tests
│   │   │   └── projects/           # Project tests
│   │   └── mobile/                 # Mobile tests
│   └── integration/                # End-to-end tests
├── core/                           # Core frameworks
│   ├── api/                        # API client
│   ├── ui/                         # Page object base
│   └── auth/                       # Auth helpers
├── fixtures/                       # Pytest fixtures
├── data/
│   └── factories/                  # Test data generation
├── utils/                          # Utilities
│   ├── logger.py                   # Logging
│   ├── retries.py                  # Retry logic
│   └── waits.py                    # Wait conditions
├── config/                         # Configuration files
├── reports/                        # Test reports
├── conftest.py                     # Pytest root config
├── pytest.ini                      # Pytest settings
├── requirements.txt                # Python dependencies
└── README.md                       # This file
```

## Setup Instructions

### 1. Prerequisites
- Python 3.9 or higher
- pip (Python package manager)

### 2. Installation

```bash
# Clone/navigate to project directory
cd test-automation

# Create virtual environment (optional but recommended)
python -m venv venv
.\venv\Scripts\activate  # Windows
source venv/bin/activate  # macOS/Linux

# Install dependencies
pip install -r requirements.txt

# Install Playwright browsers
playwright install
```

### 3. Environment Configuration

Create a `.env` file in the project root:

```
# API Configuration
WF_API_BASE=https://api.workflowpro.com
WF_API_TOKEN=your_api_token_here
WF_API_TIMEOUT=30

# Web UI Configuration
WF_WEB_BASE=https://app.workflowpro.com
WF_TIMEOUT=15000

# Test Credentials
WF_EMAIL_ADMIN=admin@company1.com
WF_EMAIL_ADMIN_C2=admin@company2.com
WF_EMAIL_USER=user@company2.com
WF_PASSWORD=password123

# 2FA Configuration (optional)
WF_REQUIRE_2FA=false
WF_OTP_CODE=123456

# Environment
WF_ENV=dev
```

## Running Tests

### Run All Tests
```bash
pytest tests/ -v
```

### Run Specific Test Suite
```bash
# Integration tests only
pytest tests/integration/ -v

# Web UI tests
pytest tests/ui/web/ -v

# API tests
pytest tests/api/ -v
```

### Run Specific Test
```bash
pytest tests/integration/test_project_creation_flow.py::TestProjectCreationFlow::test_project_creation_api_to_web_ui -v
```

### Run by Marker
```bash
# Run integration tests
pytest -m integration -v

# Run web tests
pytest -m web -v

# Run multi-tenant tests
pytest -m multi_tenant -v

# Run edge case tests
pytest -m edge_case -v
```

### Run with Options
```bash
# Show output and disable capture
pytest tests/ -v -s

# Stop on first failure
pytest tests/ -v -x

# Run last N failed tests
pytest tests/ --lf

# Run with coverage (if installed)
pytest tests/ --cov=core --cov-report=html
```

## Test Structure

### Part 1: Fixed Flaky Tests
**File**: `tests/ui/web/auth/test_login_fixed.py`

Fixed issues:
- ✓ Added proper waits using Playwright's `expect()` and `networkidle`
- ✓ Handled 2FA flows
- ✓ Proper test isolation with context cleanup
- ✓ Increased timeouts for slow CI environments
- ✓ Better error logging and assertions

Tests:
- `test_user_login`: User authentication flow
- `test_multi_tenant_access`: Multi-tenant data isolation
- `test_login_with_slow_network`: Edge case with slow network

### Part 2: Framework Design
**Files**: 
- Core classes: `core/api/api_client.py`, `core/ui/page_object.py`
- Page objects: `tests/ui/web/pages/`
- Fixtures: `fixtures/`
- Data factories: `data/factories/`

Design highlights:
- Base classes eliminate code duplication
- Fixture-based setup/teardown
- Centralized configuration
- Automatic test data cleanup
- Tenant-aware API client
- Page object pattern for UI tests

### Part 3: API + UI Integration Tests
**File**: `tests/integration/test_project_creation_flow.py`

Tests:
- `test_project_creation_api_to_web_ui`: Create via API, verify in UI
- `test_project_creation_with_multiple_properties`: Complex project creation
- `test_tenant_isolation_project_hidden_from_other_tenant`: Security validation
- `test_project_creation_with_slow_network`: Network resilience
- `test_multiple_projects_creation_and_display`: Multiple entity handling

Features:
- API layer for fast, reliable data creation
- UI layer for user-facing verification
- Retry logic for flaky operations
- Tenant isolation validation
- Automatic cleanup via fixtures
- Comprehensive error logging

## Key Classes

### ApiClient (`core/api/api_client.py`)
```python
client = ApiClient(tenant="company1", token="your_token")
project = client.post("/api/v1/projects", {"name": "Test"})
client.delete(f"/api/v1/projects/{project['id']}")
```

### BasePage (`core/ui/page_object.py`)
```python
page = BasePage(playwright_page, tenant="company1")
page.navigate("/login")
page.wait_for_element(".welcome-message")
text = page.get_text(".some-element")
```

### ProjectFactory (`data/factories/project_factory.py`)
```python
factory = ProjectFactory(api_client)
project = factory.create_project(name="Test Project")
factory.cleanup()  # Cleanup after test
```

### Retry Decorator (`utils/retries.py`)
```python
@retry(max_attempts=3, backoff=1.5, jitter=True)
def test_flaky_operation():
    # Code that might timeout
    pass
```

## Configuration Files

### Environment Variables (`.env`)
- API: `WF_API_BASE`, `WF_API_TOKEN`
- UI: `WF_WEB_BASE`, `WF_TIMEOUT`
- Credentials: Email and password for test users
- 2FA: OTP handling configuration

### Pytest Markers
- `@pytest.mark.integration` - Integration tests
- `@pytest.mark.web` - Web UI tests
- `@pytest.mark.api` - API tests
- `@pytest.mark.multi_tenant` - Multi-tenant tests
- `@pytest.mark.edge_case` - Edge case tests

## Troubleshooting

### Browser Installation Issues
```bash
playwright install chromium
```

### Dependency Conflicts
```bash
pip install --upgrade -r requirements.txt
```

### Test Timeouts
- Increase `WF_TIMEOUT` in `.env` for slow environments
- Check network connectivity to test server
- Review server logs for performance issues

### Authentication Failures
- Verify `WF_API_TOKEN` is valid
- Check test credentials in `.env`
- Confirm 2FA settings match `WF_REQUIRE_2FA`

### Tenant-Related Issues
- Ensure API token has access to both tenants
- Verify tenant IDs in environment configuration
- Check test data cleanup in `reports/` directory

## Best Practices

1. **Always use fixtures** for setup/teardown
2. **Use page objects** for UI interaction
3. **Leverage retry logic** for flaky operations
4. **Keep tests focused** - one scenario per test
5. **Use meaningful assertions** with clear error messages
6. **Log important operations** for debugging
7. **Clean up test data** after each test
8. **Use markers** to organize and filter tests

## Reporting

Tests generate logs in `test_execution.log` and screenshots of failures in `reports/failures/`.

For detailed reporting:
```bash
pytest tests/ --alluredir=reports/allure
allure serve reports/allure
```

## CI/CD Integration

For Jenkins, GitHub Actions, or GitLab CI, set environment variables:

```yaml
WF_API_BASE: https://api.workflowpro.com
WF_API_TOKEN: ${{ secrets.API_TOKEN }}
WF_WEB_BASE: https://app.workflowpro.com
WF_EMAIL_ADMIN: admin@company1.com
WF_PASSWORD: ${{ secrets.TEST_PASSWORD }}
```

## Contributing

1. Follow the existing test structure
2. Use page objects for UI interactions
3. Add appropriate pytest markers
4. Document test purpose in docstring
5. Ensure cleanup fixtures are used
6. Test locally before committing

## Support

For issues or questions:
1. Check test logs: `test_execution.log`
2. Review screenshots: `reports/failures/`
3. Check environment configuration: `.env`
4. Verify test credentials have correct permissions
