"""Client for the CRM 'add note' API, with retries.

The CRM de-duplicates writes that carry the same idempotency key.
"""

from __future__ import annotations

import time
import uuid
from collections.abc import Callable

from helpdesk.ports.crm_api import CrmApi, CrmTimeout


class CrmClient:
    def __init__(self, api: CrmApi, max_attempts: int = 3, backoff_seconds: float = 0.2,
                 sleep: Callable[[float], None] = time.sleep):
        self._api = api
        self._max_attempts = max_attempts
        self._backoff = backoff_seconds
        self._sleep = sleep

    def add_note(self, customer_id: str, text: str) -> str:
        last_error: Exception | None = None
        key = str(uuid.uuid4()) # One key per call, so that retries don't create duplicates in the CRM.
        for attempt in range(1, self._max_attempts + 1):
            try:
                return self._api.add_note(customer_id, text, idempotency_key=key)
            except CrmTimeout as exc:
                last_error = exc
                self._sleep(self._backoff * attempt)
        raise last_error  # type: ignore[misc]