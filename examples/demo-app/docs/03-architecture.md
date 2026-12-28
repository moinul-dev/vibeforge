# 03 · Architecture — Stack & Structure — DemoApp

> Decide the tech stack, folder structure, and boundaries so the agent stops inventing a new structure every session.

**Idea:** A booking page for local tutors.  
**Audience:** parents in Dhaka  
**Stack:** boring, free-tier friendly  
**Constraints:** $0 launch budget

## Stack

_TODO: fill this in (see the prompt below)._

## Folder structure

_TODO: fill this in (see the prompt below)._

## Boundaries

_TODO: fill this in (see the prompt below)._

## Data flow

_TODO: fill this in (see the prompt below)._

## Environments

_TODO: fill this in (see the prompt below)._

## Decisions log

_TODO: fill this in (see the prompt below)._

## Scale triggers

_TODO: fill this in (see the prompt below)._

## Checklist

- [ ] Cost at launch stated
- [ ] Folder tree complete
- [ ] Decisions logged with alternatives
- [ ] Scale triggers measurable

## Pitfalls to avoid

- Choosing tech to learn, not to ship
- Structure that mirrors the framework tutorial, not the product
- No decision log — same debate every session

## Ready-to-paste prompt

```text
You are a pragmatic software architect. Read docs/01-prd.md and docs/02-design.md, then write docs/03-architecture.md.

Decide and justify:
1. Stack — language, framework, database, hosting. Prefer boring, free-tier-friendly choices; state monthly cost at launch (target $0).
2. Folder structure — the full tree, with one line per folder saying what belongs there.
3. Boundaries — what talks to what; where business logic lives; what the frontend must never do directly.
4. Data flow — one request traced end to end for the core job.
5. Environments — local / preview / production, and how config differs.
6. Decisions log — each big choice, alternatives considered, why this one (ADR-lite, 3 lines each).
7. Scale triggers — the measurable point where we revisit each choice.

Rules: no microservices for a v1, no dependency without a stated reason, every choice reversible or flagged as not.
```
