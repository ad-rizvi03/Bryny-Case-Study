"""
Login page object.
"""

import os
from playwright.sync_api import expect
from core.ui.page_object import BasePage
from utils.logger import log

class LoginPage(BasePage):
    """Login page interactions."""
    
    def login(self, email: str, password: str, tenant: str = "company1"):
        """
        Log in user with optional 2FA handling.
        
        Args:
            email: User email
            password: User password
            tenant: Tenant identifier
        """
        self.navigate(f"/login?tenant={tenant}")
        
        # Fill credentials
        self.page.get_by_placeholder("Email").fill(email)
        self.page.get_by_placeholder("Password").fill(password)
        self.page.get_by_role("button", name="Log in").click()
        
        # Handle 2FA if required
        if os.getenv("WF_REQUIRE_2FA", "false").lower() == "true":
            otp = os.getenv("WF_OTP_CODE")
            if not otp:
                raise ValueError("2FA required but WF_OTP_CODE not set")
            self.page.get_by_placeholder("One-time code").fill(otp)
            self.page.get_by_role("button", name="Verify").click()
        
        # Wait for dashboard
        expect(self.page).to_have_url(
            lambda url: "dashboard" in url,
            timeout=self.default_timeout
        )
        log.info(f"✓ Logged in as {email}")
