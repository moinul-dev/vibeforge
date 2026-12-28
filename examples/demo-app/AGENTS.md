# AGENTS.md — DemoApp

A booking page for local tutors. For: parents in Dhaka. Stack: boring, free-tier friendly.
Project docs live in `docs/` (01-prd … 15-debugging). Read the relevant
doc before changing that area; update the doc in the same commit.

## Commands
- Install: _TODO (docs/09-setup.md)_
- Run: _TODO_
- Test: _TODO (docs/14-testing.md)_
- Deploy: _TODO — approval required_

## Hard rules
- Never commit secrets; env var names only in .env.example.
- Never change pricing, payment, or auth logic without owner approval.
- Design-only changes stay design-only; drop no existing feature/content.
- Default-deny permissions; every query scoped to its owner.

## Definition of done
- Tests pass; mobile 360/390 + desktop checked; light and dark checked.
- Docs updated; secret scan clean; pushed to GitHub.

## When stuck
Stop and report what was tried. Never guess credentials, prices, or user data.
