"""
Retry Decorator
"""

import time

from functools import wraps


def retry(
    retries=3,
    delay=2,
    exceptions=(Exception,),
):

    def decorator(function):

        @wraps(function)
        def wrapper(*args, **kwargs):

            last_exception = None

            for _ in range(retries):

                try:

                    return function(*args, **kwargs)

                except exceptions as error:

                    last_exception = error

                    time.sleep(delay)

            raise last_exception

        return wrapper

    return decorator