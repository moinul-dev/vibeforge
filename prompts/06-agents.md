# 06 · Agents — Rules & Guardrails

Write the standing orders for your AI agent: what it may do alone, what needs approval, and how it proves work is done.

**Inputs:** docs/01-prd.md … docs/05-api.md, Your risk tolerance (spend, deploys, sends)
**Outputs:** AGENTS.md, docs/06-agents.md

## Copy-paste prompt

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

## Checklist

- [ ] Exact commands listed
- [ ] Approval gates explicit
- [ ] Definition of done checkable
- [ ] Under 120 lines

## Pitfalls

- Rules so vague they cannot be broken ('write clean code')
- No deploy/spend gate
- Agent re-asking what the docs already answer
