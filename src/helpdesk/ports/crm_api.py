"""CRM client add note contract.

"""

from __future__ import annotations

from typing import Protocol


class CrmTimeout(Exception):
    """The CRM did not answer in time. The write MAY or may not have happened."""


class CrmApi(Protocol):
    def add_note(self, customer_id: str, text: str, idempotency_key: str) -> str: ...