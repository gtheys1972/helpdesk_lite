"""Client for the CRM 'add note' API, with retries.

The CRM de-duplicates writes that carry the same idempotency key.
"""
from __future__ import annotations

import time
import uuid
from typing import Protocol


class CrmTimeout(Exception):
    """The CRM did not answer in time. The write MAY or may not have happened."""


class CrmApi(Protocol):
    def add_note(self, customer_id: str, text: str, idempotency_key: str) -> str: ...


class CrmClient:
    def __init__(self, api: CrmApi, max_attempts: int = 3, backoff_seconds: float = 0.2,
                 sleep=time.sleep):
        self._api = api
        self._max_attempts = max_attempts
        self._backoff = backoff_seconds
        self._sleep = sleep

    def add_note(self, customer_id: str, text: str) -> str:
        last_error: Exception | None = None
        key = str(uuid.uuid4()) # Generate a unique idempotency key
        for attempt in range(1, self._max_attempts + 1):
            try:
                return self._api.add_note(customer_id, text, idempotency_key=key)
            except CrmTimeout as exc:
                last_error = exc
                self._sleep(self._backoff * attempt)
        raise last_error  # type: ignore[misc]


class FakeCrm:
    """In-memory CRM used by tests and local runs.

    `timeouts_after_write`: number of calls that store the note but then
    raise CrmTimeout anyway (simulates a slow CRM / lost response).
    """

    def __init__(self, timeouts_after_write: int = 0):
        self.notes: dict[str, tuple[str, str]] = {}
        self._timeouts_left = timeouts_after_write

    def add_note(self, customer_id: str, text: str, idempotency_key: str) -> str:
        if idempotency_key not in self.notes:
            self.notes[idempotency_key] = (customer_id, text)
        if self._timeouts_left > 0:
            self._timeouts_left -= 1
            raise CrmTimeout("CRM response lost")
        return idempotency_key

    def notes_for(self, customer_id: str) -> list[str]:
        return [t for (c, t) in self.notes.values() if c == customer_id]
