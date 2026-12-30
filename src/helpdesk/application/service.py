"""Orchestrates: route the ticket, then log the decision on the customer record."""
from __future__ import annotations

from helpdesk.application.crm_client import CrmClient
from helpdesk.domain.models import RoutingDecision, Ticket
from helpdesk.domain.router import route


def process_ticket(ticket: Ticket, crm: CrmClient) -> RoutingDecision:
    decision = route(ticket)
    crm.add_note(
        ticket.customer_id,
        f"Ticket {ticket.ticket_id} routed to {decision.queue}, due {decision.due_at:%Y-%m-%d}",
    )
    return decision
