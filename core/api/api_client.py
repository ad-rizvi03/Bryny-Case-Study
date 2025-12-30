"""
Base API client for WorkFlow Pro backend.
"""

import requests
import os
from typing import Dict, Any
from utils.logger import log

class ApiClient:
    """
    Base API client with tenant support and authentication.
    """
    
    def __init__(self, tenant: str = "company1", token: str = None):
        """
        Initialize API client.
        
        Args:
            tenant: Tenant ID (company1, company2, etc.)
            token: Bearer token for authentication
        """
        self.base_url = os.getenv("WF_API_BASE", "https://api.workflowpro.com")
        self.tenant = tenant
        self.token = token or os.getenv("WF_API_TOKEN")
        self.timeout = int(os.getenv("WF_API_TIMEOUT", 30))
    
    def _headers(self) -> Dict[str, str]:
        """Get request headers with auth and tenant."""
        return {
            "Authorization": f"Bearer {self.token}",
            "X-Tenant-ID": self.tenant,
            "Content-Type": "application/json",
        }
    
    def post(self, endpoint: str, json_data: dict) -> Dict[str, Any]:
        """
        POST request.
        
        Args:
            endpoint: API endpoint
            json_data: Request body
            
        Returns:
            Response JSON
        """
        url = f"{self.base_url}{endpoint}"
        log.info(f"POST {url} (tenant: {self.tenant})")
        resp = requests.post(
            url,
            headers=self._headers(),
            json=json_data,
            timeout=self.timeout
        )
        resp.raise_for_status()
        return resp.json()
    
    def get(self, endpoint: str) -> Dict[str, Any]:
        """
        GET request.
        
        Args:
            endpoint: API endpoint
            
        Returns:
            Response JSON
        """
        url = f"{self.base_url}{endpoint}"
        log.info(f"GET {url} (tenant: {self.tenant})")
        resp = requests.get(
            url,
            headers=self._headers(),
            timeout=self.timeout
        )
        resp.raise_for_status()
        return resp.json()
    
    def delete(self, endpoint: str) -> bool:
        """
        DELETE request.
        
        Args:
            endpoint: API endpoint
            
        Returns:
            True if successful
        """
        url = f"{self.base_url}{endpoint}"
        log.info(f"DELETE {url} (tenant: {self.tenant})")
        resp = requests.delete(
            url,
            headers=self._headers(),
            timeout=self.timeout
        )
        resp.raise_for_status()
        return resp.status_code == 204
