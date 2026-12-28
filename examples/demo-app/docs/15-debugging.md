# 15 · Debugging — When It Breaks — DemoApp

> A calm playbook: reproduce, isolate, read logs, fix the cause, add the regression test, write it down.

**Idea:** A booking page for local tutors.  
**Audience:** parents in Dhaka  
**Stack:** boring, free-tier friendly  
**Constraints:** $0 launch budget

## First 10 minutes

_TODO: fill this in (see the prompt below)._

## Where logs live

_TODO: fill this in (see the prompt below)._

## Isolate

_TODO: fill this in (see the prompt below)._

## Common failures

_TODO: fill this in (see the prompt below)._

## Fix rules

_TODO: fill this in (see the prompt below)._

## Regression

_TODO: fill this in (see the prompt below)._

## Incident notes

_TODO: fill this in (see the prompt below)._

## Escalation

_TODO: fill this in (see the prompt below)._

## Checklist

- [ ] Reproduce before fixing
- [ ] Symptom→cause table
- [ ] Regression test rule
- [ ] Incident template

## Pitfalls to avoid

- Changing three things at once
- Fixing the symptom, shipping the cause
- No written note — same bug next month

## Ready-to-paste prompt

```text
Write docs/15-debugging.md: the debugging playbook for this project.

Include:
1. First 10 minutes — reproduce reliably, note exact input/state, check recent changes, read the actual error.
2. Where logs live — app, database, provider dashboards, browser console; what to search for.
3. Isolate — bisect by layer (UI → API → DB → provider); one hypothesis at a time, stated before testing.
4. Common failures — table: symptom → likely cause → check → fix (auth loops, CORS, migration drift, webhook misses, cache staleness, env mismatch).
5. Fix rules — fix the cause not the symptom, smallest change, no unrelated refactors in a hotfix.
6. Regression — failing test first, then fix, then full suite.
7. Incident notes — template: what broke, impact, root cause, fix, prevention; stored where.
8. Escalation — when to stop and ask a human, and what evidence to bring.

Rules: never 'fix' by retrying blindly, never edit production data without a backup and a written plan, never declare fixed without reproducing the original failure first.
```
