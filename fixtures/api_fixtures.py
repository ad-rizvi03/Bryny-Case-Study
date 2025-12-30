"""
API fixtures for test suite.
"""

import pytest
import os
from core.api.api_client import ApiClient

@pytest.fixture
def company1_api_client():
    """Authenticated API client for Company1."""
    return ApiClient(
        tenant="company1",
        token=os.getenv("WF_API_TOKEN")
    )

@pytest.fixture
def company2_api_client():
    """Authenticated API client for Company2."""
    return ApiClient(
        tenant="company2",
        token=os.getenv("WF_API_TOKEN")
    )

@pytest.fixture
def authenticated_api_client(company1_api_client):
    """Default authenticated API client."""
    return company1_api_client
