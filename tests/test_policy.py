from datetime import datetime

from helpdesk.domain.models import Priority
from helpdesk.domain.policy import due_date


def test_p1_is_same_day() -> None:
    created = datetime(2027, 1, 6, 9, 0)  # Wednesday
    assert due_date(created, Priority.P1) == created

def test_p3_midweek() -> None:
    created = datetime(2027, 1, 4, 9, 0)  # Monday
    assert due_date(created, Priority.P3) == datetime(2027, 1, 7, 9, 0)  # Thursday

def test_p2_endofweek() -> None:
    created = datetime(2027, 1, 8, 9, 0)  # Friday
    assert due_date(created, Priority.P2) == datetime(2027, 1, 11, 9, 0)  # Monday (Saturday and Sunday are skipped)