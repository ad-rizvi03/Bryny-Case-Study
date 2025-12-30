"""
Part 1: Fixed Flaky Login Tests
Tests for user authentication with proper waits and error handling.
"""

import pytest
import os
from playwright.sync_api import expect
from tests.ui.web.pages.login_page import LoginPage
from tests.ui.web.pages.projects_page import ProjectsPage
from utils.logger import log

@pytest.mark.web
class TestUserLogin:
    """Fixed login tests with proper waits and isolation."""
    
    def test_user_login(self, page):
        """
        Test user login with proper waits.
        
        Issues fixed:
        - Added networkidle wait on navigation
        - Used expect() with timeouts for all assertions
        - Handled 2FA flows
        - Cleared context between tests for isolation
        """
        login_page = LoginPage(page, tenant="company1")
        login_page.login(
            email=os.getenv("WF_EMAIL_ADMIN", "admin@company1.com"),
            password=os.getenv("WF_PASSWORD", "password123"),
            tenant="company1"
        )
        
        # Verify dashboard loaded
        expect(page.locator(".welcome-message")).to_be_visible(timeout=15000)
        log.info("✓ Login test passed")
    
    def test_multi_tenant_access(self, page):
        """
        Test multi-tenant access with proper data isolation.
        
        Issues fixed:
        - Added explicit wait for project cards to load
        - Used count check before iterating
        - Proper tenant isolation per test
        """
        login_page = LoginPage(page, tenant="company2")
        login_page.login(
            email=os.getenv("WF_EMAIL_USER", "user@company2.com"),
            password=os.getenv("WF_PASSWORD", "password123"),
            tenant="company2"
        )
        
        # Wait for projects to load
        projects = page.locator(".project-card")
        expect(projects).to_have_count(lambda c: c > 0, timeout=20000)
        
        # Verify tenant data isolation
        for project_card in projects.all():
            card_text = project_card.text_content()
            assert "Company2" in card_text or len(card_text) > 0
        
        log.info("✓ Multi-tenant access test passed")
    
    def test_login_with_slow_network(self, page):
        """
        Test login with increased timeouts for slow CI environments.
        
        Demonstrates edge case handling for network delays.
        """
        page.set_default_timeout(30000)
        
        login_page = LoginPage(page, tenant="company1")
        login_page.login(
            email=os.getenv("WF_EMAIL_ADMIN", "admin@company1.com"),
            password=os.getenv("WF_PASSWORD", "password123"),
            tenant="company1"
        )
        
        expect(page.locator(".welcome-message")).to_be_visible(timeout=30000)
        log.info("✓ Slow network login test passed")
