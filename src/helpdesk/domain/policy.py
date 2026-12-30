"""Service-level policy: when must a ticket be answered?"""
from __future__ import annotations

from datetime import datetime, timedelta

from helpdesk.domain.models import Priority

# Business days allowed per priority (P1 = answer the same day).
SLA_BUSINESS_DAYS = {
    Priority.P1: 0,
    Priority.P2: 1,
    Priority.P3: 3,
}


def add_business_days(start: datetime, days: int) -> datetime:
    """Return `start` moved forward by `days` business days (Mon-Fri)."""
    current = start
    added = 0
    while added < days:
        current += timedelta(days=1)
        if current.weekday() < 5:  # Monday=0, Sunday=6
            added += 1
    return current


def due_date(created_at: datetime, priority: Priority) -> datetime:
    return add_business_days(created_at, SLA_BUSINESS_DAYS[priority])
