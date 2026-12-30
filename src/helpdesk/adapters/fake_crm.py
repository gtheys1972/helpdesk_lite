"""Client for the CRM 'add note' API, with retries.

The CRM de-duplicates writes that carry the same idempotency key.
"""
from __future__ import annotations

from helpdesk.ports.crm_api import CrmTimeout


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
