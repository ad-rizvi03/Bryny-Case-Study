"""
Logger utility for structured logging across test suite.
"""

import logging
import json
from datetime import datetime
from logging import Logger

# Configure root logger
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('test_execution.log'),
        logging.StreamHandler()
    ]
)

log = logging.getLogger("workflow_pro_tests")

def log_info(message: str):
    """Log info level message."""
    log.info(f"✓ {message}")

def log_warning(message: str):
    """Log warning level message."""
    log.warning(f"⚠ {message}")

def log_error(message: str):
    """Log error level message."""
    log.error(f"✗ {message}")
