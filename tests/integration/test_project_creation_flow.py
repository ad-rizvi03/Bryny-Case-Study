"""
Part 3: API + UI Integration Tests
Tests for complete project creation flow across API, Web UI, and validation.
"""

import pytest
import time
import os
from datetime import datetime
from playwright.sync_api import expect, Page
from tests.ui.web.pages.login_page import LoginPage
from tests.ui.web.pages.projects_page import ProjectsPage
from data.factories.project_factory import ProjectFactory
from utils.logger import log
from utils.retries import retry

@pytest.mark.integration
@pytest.mark.e2e
class TestProjectCreationFlow:
    """End-to-end project creation and visibility across platforms."""
    
    @retry(max_attempts=3, backoff=1.5, jitter=True)
    def test_project_creation_api_to_web_ui(
        self,
        project_factory_c1,
        page: Page,
    ):
        """
        Create project via API → Verify in web UI
        
        Strategy:
        - Use API for fast, reliable project creation
        - Web UI verify for user-facing functionality
        - Retry on timeout (handles slow network in CI)
        """
        # Step 1: Create project via API
        project = project_factory_c1.create_project(
            name="Test_Project_WebUI",
            description="E2E test project"
        )
        assert project["id"], "Project ID should not be empty"
        assert project["status"] == "active", "Project status should be active"
        
        # Step 2: Log in to web UI (Company1)
        login_page = LoginPage(page, tenant="company1")
        login_page.login(
            email=os.getenv("WF_EMAIL_ADMIN", "admin@company1.com"),
            password=os.getenv("WF_PASSWORD", "password123"),
            tenant="company1"
        )
        
        # Step 3: Verify project appears in dashboard
        projects_page = ProjectsPage(page, tenant="company1")
        found = projects_page.search_project(project["name"])
        assert found, f"Project '{project['name']}' not found in UI after creation"
        
        # Step 4: Open project and verify details
        projects_page.open_project(project["name"])
        log.info("✓ Project creation flow test passed (API → Web UI)")
    
    def test_project_creation_with_multiple_properties(
        self,
        project_factory_c1,
        page: Page,
    ):
        """Test project creation with various properties."""
        # Create project with multiple properties
        project = project_factory_c1.create_project(
            name="Complex_Project_" + datetime.now().strftime("%H%M%S"),
            description="Complex project with multiple attributes"
        )
        
        # Verify in UI
        login_page = LoginPage(page, tenant="company1")
        login_page.login(
            email=os.getenv("WF_EMAIL_ADMIN", "admin@company1.com"),
            password=os.getenv("WF_PASSWORD", "password123"),
            tenant="company1"
        )
        
        projects_page = ProjectsPage(page, tenant="company1")
        found = projects_page.search_project(project["name"])
        assert found, "Project with multiple properties not found"
        log.info("✓ Complex project creation test passed")
    
    def test_tenant_isolation_project_hidden_from_other_tenant(
        self,
        project_factory_c1,
        page: Page,
    ):
        """
        Verify tenant isolation: Project from Company1 hidden from Company2
        
        Security Strategy:
        - Create project in Company1 via API
        - Verify visible to Company1 admin
        - Log in as Company2 admin, confirm project NOT visible
        - Prevents data leakage across tenants
        """
        # Step 1: Create project in Company1
        project = project_factory_c1.create_project(
            name="Test_Isolated_Project"
        )
        
        # Step 2: Verify visible to Company1
        login_page = LoginPage(page, tenant="company1")
        login_page.login(
            email=os.getenv("WF_EMAIL_ADMIN", "admin@company1.com"),
            password=os.getenv("WF_PASSWORD", "password123"),
            tenant="company1"
        )
        
        projects_page = ProjectsPage(page, tenant="company1")
        found = projects_page.search_project(project["name"])
        assert found, "Project should be visible to Company1"
        log.info("✓ Project visible to Company1 (owner)")
        
        # Step 3: Clear session and log in as Company2
        page.context.clear_cookies()
        page.goto(f"{projects_page.base_url}/logout")
        
        login_page = LoginPage(page, tenant="company2")
        login_page.login(
            email=os.getenv("WF_EMAIL_ADMIN_C2", "admin@company2.com"),
            password=os.getenv("WF_PASSWORD", "password123"),
            tenant="company2"
        )
        
        # Step 4: Verify project HIDDEN from Company2
        projects_page = ProjectsPage(page, tenant="company2")
        found = projects_page.search_project(project["name"], timeout=5000)
        assert not found, f"Project '{project['name']}' should NOT be visible to Company2!"
        
        log.info("✓ Project correctly hidden from Company2 (isolation enforced)")
    
    def test_project_creation_with_slow_network(
        self,
        project_factory_c1,
        page: Page,
    ):
        """
        Edge Case: Slow network / slow backend response
        
        Strategy:
        - Increase timeouts for slow CI environments
        - Use networkidle waits for full page load
        - Retry on transient failures
        """
        # Simulate slower network by increasing timeouts
        page.set_default_timeout(30000)  # 30 sec for this test
        
        # Create project
        project = project_factory_c1.create_project(
            name="Test_Slow_Network"
        )
        
        # Wait longer for backend propagation
        log.info("Waiting for backend propagation on slow network...")
        time.sleep(3)
        
        # Login
        login_page = LoginPage(page, tenant="company1")
        login_page.login(
            email=os.getenv("WF_EMAIL_ADMIN", "admin@company1.com"),
            password=os.getenv("WF_PASSWORD", "password123"),
            tenant="company1"
        )
        
        # Verify with extended timeout
        projects_page = ProjectsPage(page, tenant="company1")
        found = projects_page.search_project(
            project["name"],
            timeout=30000
        )
        assert found, "Project should be found even on slow network"
        log.info("✓ Project found despite slow network")
    
    def test_multiple_projects_creation_and_display(
        self,
        project_factory_c1,
        page: Page,
    ):
        """Test creating multiple projects and verifying they all display."""
        # Create multiple projects
        projects = []
        for i in range(3):
            project = project_factory_c1.create_project(
                name=f"Test_Project_{i}_{datetime.now().strftime('%H%M%S')}"
            )
            projects.append(project)
            time.sleep(1)  # Small delay between creations
        
        # Login and verify all projects
        login_page = LoginPage(page, tenant="company1")
        login_page.login(
            email=os.getenv("WF_EMAIL_ADMIN", "admin@company1.com"),
            password=os.getenv("WF_PASSWORD", "password123"),
            tenant="company1"
        )
        
        projects_page = ProjectsPage(page, tenant="company1")
        visible_projects = projects_page.get_visible_projects()
        
        # Verify all created projects are visible
        for project in projects:
            assert any(project["name"] in vp for vp in visible_projects), \
                f"Project '{project['name']}' not found in visible projects"
        
        log.info(f"✓ All {len(projects)} projects created and visible")
