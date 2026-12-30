"""CRM client add note contract.

"""

from __future__ import annotations

from typing import Protocol


class CrmApi(Protocol):
    def add_note(self, customer_id: str, text: str, idempotency_key: str) -> str: ...