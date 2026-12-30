from datetime import datetime

from helpdesk.domain.models import Priority, Ticket
from helpdesk.domain.router import route


def make(language="fr", subject="Question", body="Bonjour", priority=Priority.P3):
    return Ticket("T-1", "C-1", subject, body, language, priority, datetime(2027, 1, 4, 10, 0))


def test_french_goes_to_french_queue():
    assert route(make(language="fr")).queue == "support-fr"


def test_uppercase_language_is_accepted():
    assert route(make(language="EN")).queue == "support-en"


def test_belgian_dutch_goes_to_dutch_queue():
    assert route(make(language="nl-BE")).queue == "support-nl"


def test_billing_words_are_tagged():
    assert "billing" in route(make(subject="Ma facture est fausse")).tags
