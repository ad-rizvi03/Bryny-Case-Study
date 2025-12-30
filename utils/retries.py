"""
Retry decorator for handling flaky operations.
"""

import functools
import time
import random
from utils.logger import log

def retry(max_attempts=3, backoff=1.5, jitter=True):
    """
    Retry decorator for flaky operations.
    
    Args:
        max_attempts: Maximum number of retry attempts
        backoff: Multiplier for exponential backoff
        jitter: Add random jitter to wait time
    """
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(1, max_attempts + 1):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    if attempt == max_attempts:
                        log_error(f"All {max_attempts} attempts failed for {func.__name__}")
                        raise
                    wait_time = backoff ** (attempt - 1)
                    if jitter:
                        wait_time += random.uniform(0, 1)
                    log.warning(
                        f"Attempt {attempt}/{max_attempts} failed: {e}. "
                        f"Retrying in {wait_time:.1f}s..."
                    )
                    time.sleep(wait_time)
        return wrapper
    return decorator
