from datetime import datetime

from helpdesk.adapters.fake_crm import FakeCrm
from helpdesk.application.crm_client import CrmClient
from helpdesk.application.service import process_ticket
from helpdesk.domain.models import Priority, Ticket


def test_happy_path_writes_one_note() -> None:
    api = FakeCrm()
    ticket = Ticket("T-9", "C-9", "Hello", "Need help", "en", Priority.P3, datetime(2027, 1, 4, 9))
    decision = process_ticket(ticket, CrmClient(api, sleep=lambda s: None))
    assert decision.queue == "support-en"
    assert len(api.notes_for("C-9")) == 1

def test_no_duplicate_notes() -> None:
    api = FakeCrm(1)
    ticket = Ticket("T-9", "C-9", "Hello", "Need help", "en", Priority.P3, datetime(2027, 1, 4, 9))
    process_ticket(ticket, CrmClient(api, sleep=lambda s: None)) #avoid creation of local variable 'decision' which is not used
    assert len(api.notes_for("C-9")) == 1