"""
Custom wait conditions and helpers.
"""

import time
from typing import Callable

def wait_for_condition(condition: Callable, timeout: int = 30, poll_interval: int = 1):
    """
    Wait for a condition to be true.
    
    Args:
        condition: Callable that returns True/False
        timeout: Maximum wait time in seconds
        poll_interval: Check interval in seconds
    
    Returns:
        True if condition met, False if timeout
    """
    start_time = time.time()
    while time.time() - start_time < timeout:
        try:
            if condition():
                return True
        except Exception:
            pass
        time.sleep(poll_interval)
    return False
