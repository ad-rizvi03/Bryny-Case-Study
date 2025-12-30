"""
UI fixtures for test suite.
"""

import pytest
from playwright.sync_api import sync_playwright, Page
import os

@pytest.fixture
def page():
    """Provide Playwright page with default settings."""
    with sync_playwright() as p:
        browser = p.chromium.launch(
            headless=True,
            args=["--disable-dev-shm-usage"]
        )
        context = browser.new_context(
            viewport={"width": 1280, "height": 720},
        )
        page = context.new_page()
        yield page
        context.close()
        browser.close()

@pytest.fixture
def web_page(page: Page) -> Page:
    """Provide Playwright page with consistent settings."""
    page.set_viewport_size({"width": 1280, "height": 720})
    yield page
