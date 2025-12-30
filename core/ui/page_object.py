"""
Base Page Object for Playwright-based testing.
"""

import os
from playwright.sync_api import Page, expect
from utils.logger import log

class BasePage:
    """
    Base page object with common actions and waits.
    """
    
    def __init__(self, page: Page, tenant: str = "company1"):
        """
        Initialize base page.
        
        Args:
            page: Playwright Page object
            tenant: Tenant identifier
        """
        self.page = page
        self.tenant = tenant
        self.base_url = os.getenv("WF_WEB_BASE", "https://app.workflowpro.com")
        self.default_timeout = int(os.getenv("WF_TIMEOUT", 15000))
    
    def navigate(self, path: str, wait_until: str = "networkidle"):
        """
        Navigate to a URL path.
        
        Args:
            path: URL path
            wait_until: Wait condition (load, domcontentloaded, networkidle)
        """
        url = f"{self.base_url}{path}?tenant={self.tenant}"
        log.info(f"Navigating to {url}")
        self.page.goto(url, wait_until=wait_until)
    
    def wait_for_element(self, locator_str: str, timeout: int = None):
        """
        Wait for element to be visible.
        
        Args:
            locator_str: Locator selector
            timeout: Wait timeout in ms
        """
        timeout = timeout or self.default_timeout
        expect(self.page.locator(locator_str)).to_be_visible(timeout=timeout)
    
    def click_and_wait(self, locator_str: str):
        """
        Click element and wait for load.
        
        Args:
            locator_str: Locator selector
        """
        self.page.locator(locator_str).click()
        self.page.wait_for_load_state("networkidle")
    
    def fill_input(self, locator_str: str, text: str):
        """
        Fill input field.
        
        Args:
            locator_str: Locator selector
            text: Text to fill
        """
        self.page.locator(locator_str).fill(text)
    
    def get_text(self, locator_str: str) -> str:
        """
        Get element text content.
        
        Args:
            locator_str: Locator selector
            
        Returns:
            Text content
        """
        return self.page.locator(locator_str).text_content()
