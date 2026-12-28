# 15 · Debugging — When It Breaks

A calm playbook: reproduce, isolate, read logs, fix the cause, add the regression test, write it down.

**Inputs:** docs/09-setup.md troubleshooting, Where logs live
**Outputs:** docs/15-debugging.md

## Copy-paste prompt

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

## Checklist

- [ ] Reproduce before fixing
- [ ] Symptom→cause table
- [ ] Regression test rule
- [ ] Incident template

## Pitfalls

- Changing three things at once
- Fixing the symptom, shipping the cause
- No written note — same bug next month
