# 06 · Agents — Rules & Guardrails — DemoApp

> Write the standing orders for your AI agent: what it may do alone, what needs approval, and how it proves work is done.

**Idea:** A booking page for local tutors.  
**Audience:** parents in Dhaka  
**Stack:** boring, free-tier friendly  
**Constraints:** $0 launch budget

## Project summary

_TODO: fill this in (see the prompt below)._

## Commands

_TODO: fill this in (see the prompt below)._

## Hard rules

_TODO: fill this in (see the prompt below)._

## Approval gates

_TODO: fill this in (see the prompt below)._

## Definition of done

_TODO: fill this in (see the prompt below)._

## Style

_TODO: fill this in (see the prompt below)._

## When stuck

_TODO: fill this in (see the prompt below)._

## Checklist

- [ ] Exact commands listed
- [ ] Approval gates explicit
- [ ] Definition of done checkable
- [ ] Under 120 lines

## Pitfalls to avoid

- Rules so vague they cannot be broken ('write clean code')
- No deploy/spend gate
- Agent re-asking what the docs already answer

## Ready-to-paste prompt

```text
You are setting up guardrails for an AI coding agent on this project. Read docs/01–05, then write AGENTS.md (short, loaded every session) and docs/06-agents.md (the long version).

AGENTS.md must contain:
1. Project in 3 lines + where the docs live.
2. Commands — install, run, test, lint, build, deploy (exact, copy-pasteable).
3. Hard rules — never commit secrets, never delete data, never change pricing/payment/auth logic without approval, design-only changes stay design-only.
4. Approval gates — deploys, external sends, spending, schema migrations: what the agent may do alone vs must ask.
5. Definition of done — tests pass, mobile 360/390 checked, screenshot critiqued, docs updated, pushed.
6. Style — naming, file size limits, comment policy, commit message format.
7. When stuck — stop and report what was tried; never guess credentials, prices, or user data.

Keep AGENTS.md under 120 lines. Every rule must be enforceable, not aspirational.
```
