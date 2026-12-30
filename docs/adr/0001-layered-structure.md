# ADR-0001: Layered structure (ports & adapters)

Status: Accepted · Date: 2026-12-30

## Context
helpdesk-lite will connect to several external systems (CRMs such as
Salesforce or Zendesk, an HTTP API, later an LLM and a queue). In a flat
structure, business rules and integration code are mixed: swapping the CRM
or testing without it means touching business code.

## Options
A. Keep flat modules — simplest today, but every integration leaks into business code.
B. Layers with ports & adapters — business code depends only on contracts it owns.
C. Framework-centric (logic inside FastAPI handlers) — fast to start,
   but business rules become hard to test and tied to one framework.

## Decision
Option B, with four packages and one rule: **dependencies point inwards**.
- domain: business concepts and rules (Ticket, SLA, routing). Imports nothing outside domain.
- application: use cases that orchestrate domain and ports (process_ticket, CrmClient retry policy).
- ports: contracts the application needs from the outside (CrmApi, CrmTimeout).
- adapters: implementations of ports for real or fake systems (FakeCrm, later SalesforceCrm, FastAPI).
Check: `grep -rn --include='*.py' "helpdesk.adapters" src/helpdesk/domain src/helpdesk/application` returns nothing.

## Consequences
+ A new CRM = a new adapter + wiring; domain and application untouched.
+ Domain and application are tested with fakes, without network or framework.
+ The rule is simple to review and can be enforced later in CI (import-linter).
− More files and indirection for a small codebase.
− Data must be mapped at the edges (e.g. API model → domain Ticket).
− Needs discipline: one wrong import silently breaks the rule until it is checked automatically.