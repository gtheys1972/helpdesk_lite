# helpdesk-lite

A small piece of a customer-service pipeline: it routes incoming tickets to a
language queue, computes the answer deadline (SLA) and logs the decision as a
note on the customer record in the CRM.

```
ticket ──► router.route() ──► policy.due_date()
              │
              └──► service.process_ticket() ──► CrmClient.add_note() ──► CRM API
```

## Run it

```bash
uv sync          # or: python -m venv .venv && pip install pytest ruff
uv run pytest
uv run ruff check .
```

## Open issues (from the ops channel)

- **#101** CI is red since yesterday's merge.
- **#102** "Belgian Dutch-speaking customers keep getting answers from the English team."
- **#103** "A customer opened a P2 ticket on Friday afternoon. The dashboard says it is
  due Saturday. We are closed on Saturday."
- **#104** "During Tuesday's CRM slowness, some customers ended up with the same note
  two or three times on their record. CRM vendor says their de-duplication works."
