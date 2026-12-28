# 14 · Testing — Prove It Works — DemoApp

> A test plan the agent actually runs: unit, integration, end-to-end, mobile, and the pre-launch sweep.

**Idea:** A booking page for local tutors.  
**Audience:** parents in Dhaka  
**Stack:** boring, free-tier friendly  
**Constraints:** $0 launch budget

## Pyramid

_TODO: fill this in (see the prompt below)._

## Critical paths

_TODO: fill this in (see the prompt below)._

## Test data

_TODO: fill this in (see the prompt below)._

## Commands

_TODO: fill this in (see the prompt below)._

## Manual QA

_TODO: fill this in (see the prompt below)._

## Regression rule

_TODO: fill this in (see the prompt below)._

## CI

_TODO: fill this in (see the prompt below)._

## Pre-launch sweep

_TODO: fill this in (see the prompt below)._

## Checklist

- [ ] Critical paths named
- [ ] One command runs everything
- [ ] Mobile + dark QA listed
- [ ] Bug → test-first rule

## Pitfalls to avoid

- Testing only the happy path
- Flaky tests everyone ignores
- No test for permissions/ownership

## Ready-to-paste prompt

```text
Write docs/14-testing.md: the testing strategy for this project.

Include:
1. Pyramid — what is unit, integration, and end-to-end here, with example test names from real features.
2. Coverage targets — the critical paths that must be tested (core job, auth, payment, permissions), not a vanity percentage.
3. Test data — fixtures/seeds, how tests stay isolated and repeatable.
4. Commands — exact commands for each layer, and the one command that runs everything.
5. Manual QA — mobile 360/390 + desktop screenshot checklist, light/dark, slow-network, empty/error states.
6. Regression rule — every bug gets a failing test before its fix.
7. CI — what runs on every push; a red build blocks deploy.
8. Pre-launch sweep — the final checklist with owners and evidence (screenshot/log) per item.

Rules: a feature is not done because it rendered once; it is done when its acceptance tests pass and the states were seen with eyes.
```
