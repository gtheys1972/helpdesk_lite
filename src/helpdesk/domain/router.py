"""Decide which team queue handles a ticket."""
from __future__ import annotations

from helpdesk.domain.models import RoutingDecision, Ticket
from helpdesk.domain.policy import due_date

LANGUAGE_QUEUES = {
    "fr": "support-fr",
    "nl": "support-nl",
    "en": "support-en",
}
DEFAULT_QUEUE = "support-en"

BILLING_WORDS = ("invoice", "facture", "factuur", "refund", "remboursement", "terugbetaling")


def _tags(ticket: Ticket) -> list[str]:
    text = f"{ticket.subject} {ticket.body}".lower()
    tags = []
    if any(word in text for word in BILLING_WORDS):
        tags.append("billing")
    return tags


def route(ticket: Ticket) -> RoutingDecision:
    lang = ticket.language[:2].lower() # Use only the first two letters of the language code (to handle cases like 'en-US', 'fr-CA', etc.)
    queue = LANGUAGE_QUEUES.get(lang, DEFAULT_QUEUE)
    return RoutingDecision(queue=queue, due_at=due_date(ticket.created_at, ticket.priority),
                           tags=_tags(ticket))
