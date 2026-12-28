# 10 · Features — Implementation Guides — DemoApp

> One guide per feature: behaviour, edge cases, and acceptance tests, written before the code.

**Idea:** A booking page for local tutors.  
**Audience:** parents in Dhaka  
**Stack:** boring, free-tier friendly  
**Constraints:** $0 launch budget

## Feature index

_TODO: fill this in (see the prompt below)._

## Per-feature guides

_TODO: fill this in (see the prompt below)._

## Acceptance tests

_TODO: fill this in (see the prompt below)._

## Checklist

- [ ] All four states per feature
- [ ] Edge cases enumerated
- [ ] Acceptance test per edge case
- [ ] Exact numbers, no adjectives

## Pitfalls to avoid

- Only the happy path specified
- Double-submit creating duplicates
- Error states designed after launch complaints

## Ready-to-paste prompt

```text
Read the user stories in docs/01-prd.md and the contracts in docs/05-api.md. Write docs/10-features.md with one section per feature.

Each feature section:
1. Story — the user story it serves.
2. Happy path — numbered steps from entry to success.
3. States — loading, empty, error, success: what the user sees in each.
4. Edge cases — empty input, huge input, double-submit, offline, expired session, permission denied.
5. Rules — validation, limits, and business rules with exact numbers.
6. Acceptance tests — given/when/then, at least one per edge case.
7. Out of scope for this feature — tempting extras we refuse for now.

Rules: if a behaviour is not written here, the agent must ask, not invent. Numbers beat adjectives: 'max 5 items' not 'a few items'.
```
