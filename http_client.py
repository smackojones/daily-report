import time as time_module
from typing import Any

import requests

MAX_REQUEST_ATTEMPTS = 3
REQUEST_TIMEOUT_SECONDS = 15


def get_json(url: str) -> Any:
    for attempt in range(MAX_REQUEST_ATTEMPTS):
        try:
            response = requests.get(url, timeout=REQUEST_TIMEOUT_SECONDS)
            response.raise_for_status()
            return response.json()
        except (requests.ConnectionError, requests.Timeout):
            if attempt == MAX_REQUEST_ATTEMPTS - 1:
                raise
            time_module.sleep(2**attempt)

    raise RuntimeError("HTTP request ended without a response")
