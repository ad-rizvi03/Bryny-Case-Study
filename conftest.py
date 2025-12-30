"""
Pytest configuration and root fixtures.
"""

import pytest
from datetime import datetime
from fixtures.api_fixtures import *
from fixtures.ui_fixtures import *
from fixtures.data_fixtures import *

# Pytest markers for test organization
def pytest_configure(config):
    """Register pytest markers."""
    config.addinivalue_line("markers", "integration: integration tests")
    config.addinivalue_line("markers", "e2e: end-to-end tests")
    config.addinivalue_line("markers", "web: web UI tests")
    config.addinivalue_line("markers", "api: API tests")
    config.addinivalue_line("markers", "multi_tenant: multi-tenant tests")
    config.addinivalue_line("markers", "edge_case: edge case tests")
    config.addinivalue_line("markers", "mobile: mobile device tests")
    config.addinivalue_line("markers", "smoke: smoke tests")


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Capture test outcome for reporting."""
    outcome = yield
    rep = outcome.get_result()
    setattr(item, f"rep_{rep.when}", rep)


@pytest.fixture(autouse=True)
def test_logging(request):
    """Log test start and end."""
    from utils.logger import log
    log.info(f"Starting test: {request.node.name}")
    yield
    log.info(f"Completed test: {request.node.name}")


@pytest.fixture(autouse=True)
def screenshot_on_failure(page, request):
    """Take screenshot on test failure."""
    yield
    if hasattr(request.node, 'rep_call') and request.node.rep_call.failed:
        try:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            screenshot_path = f"reports/failures/{request.node.name}_{timestamp}.png"
            page.screenshot(path=screenshot_path)
            print(f"Screenshot saved: {screenshot_path}")
        except Exception as e:
            print(f"Failed to capture screenshot: {e}")
