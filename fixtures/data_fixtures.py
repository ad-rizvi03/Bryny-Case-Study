"""
Data fixtures for test setup and cleanup.
"""

import pytest
from data.factories.project_factory import ProjectFactory

@pytest.fixture
def project_factory_c1(company1_api_client):
    """Project factory for Company1 with auto-cleanup."""
    factory = ProjectFactory(company1_api_client)
    yield factory
    factory.cleanup()

@pytest.fixture
def project_factory_c2(company2_api_client):
    """Project factory for Company2 with auto-cleanup."""
    factory = ProjectFactory(company2_api_client)
    yield factory
    factory.cleanup()
