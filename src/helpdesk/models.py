"""Domain objects for the helpdesk pipeline."""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum


class Priority(Enum):
    P1 = "P1"  # critical: same business day
    P2 = "P2"  # high
    P3 = "P3"  # normal


@dataclass(frozen=True)
class Ticket:
    ticket_id: str
    customer_id: str
    subject: str
    body: str
    language: str  # BCP-47 tag as received from the channel, e.g. "fr", "nl-BE", "EN"
    priority: Priority
    created_at: datetime


@dataclass
class RoutingDecision:
    queue: str
    due_at: datetime
    tags: list[str] = field(default_factory=list)
