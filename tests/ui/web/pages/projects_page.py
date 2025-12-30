"""
Projects page object.
"""

from playwright.sync_api import expect
from core.ui.page_object import BasePage
from utils.logger import log

class ProjectsPage(BasePage):
    """Projects dashboard interactions."""
    
    def search_project(self, project_name: str, timeout: int = 20000) -> bool:
        """
        Search for project by name.
        
        Args:
            project_name: Project name to search
            timeout: Search timeout in ms
            
        Returns:
            True if project found, False otherwise
        """
        search_input = self.page.get_by_placeholder("Search projects")
        
        # Wait for search input to be ready
        expect(search_input).to_be_visible(timeout=self.default_timeout)
        search_input.fill(project_name)
        
        # Wait for results
        try:
            expect(self.page.get_by_text(project_name)).to_be_visible(timeout=timeout)
            log.info(f"✓ Project '{project_name}' found in UI")
            return True
        except Exception as e:
            log.warning(f"Project '{project_name}' not found: {e}")
            return False
    
    def open_project(self, project_name: str):
        """
        Click on project to open details.
        
        Args:
            project_name: Project name
        """
        self.page.get_by_text(project_name).click()
        expect(self.page.locator(".project-detail")).to_be_visible(
            timeout=self.default_timeout
        )
        log.info(f"✓ Opened project '{project_name}'")
    
    def get_visible_projects(self) -> list:
        """
        Fetch all visible project names.
        
        Returns:
            List of project names
        """
        cards = self.page.locator(".project-card")
        expect(cards).to_have_count(lambda c: c > 0, timeout=20000)
        projects = [card.text_content() for card in cards.all()]
        log.info(f"✓ Found {len(projects)} projects in UI")
        return projects
