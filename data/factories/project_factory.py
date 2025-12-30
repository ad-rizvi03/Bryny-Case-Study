"""
Project factory for test data generation.
"""

from datetime import datetime
from typing import Dict
from core.api.api_client import ApiClient
from utils.logger import log

class ProjectFactory:
    """Generate and manage test project data."""
    
    def __init__(self, api_client: ApiClient):
        """
        Initialize project factory.
        
        Args:
            api_client: Authenticated API client
        """
        self.api_client = api_client
        self.created_ids = []
    
    def create_project(self, name: str = None, description: str = None) -> Dict:
        """
        Create project via API and track for cleanup.
        
        Args:
            name: Project name (auto-generated if None)
            description: Project description
            
        Returns:
            Project response data
        """
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        name = name or f"Test_Project_{timestamp}"
        description = description or f"Auto-generated on {timestamp}"
        
        payload = {
            "name": name,
            "description": description,
            "team_members": [],
            "settings": {"visibility": "private"}
        }
        
        log.info(f"Creating project '{name}' in tenant {self.api_client.tenant}")
        project = self.api_client.post("/api/v1/projects", payload)
        self.created_ids.append(project["id"])
        log.info(f"✓ Project created: ID={project['id']}, Name={name}")
        return project
    
    def cleanup(self):
        """Delete all created projects."""
        for project_id in self.created_ids:
            try:
                self.api_client.delete(f"/api/v1/projects/{project_id}")
                log.info(f"✓ Cleanup: Deleted project {project_id}")
            except Exception as e:
                log.warning(f"Cleanup failed for {project_id}: {e}")
