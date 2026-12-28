# 01 · PRD — Product Requirements

Turn a loose idea into a product plan an agent cannot misread: who it is for, what problem it solves, what is in scope, and what success looks like.

**Inputs:** One-paragraph idea, Target user, Any hard constraints (budget, deadline, platform)
**Outputs:** docs/01-prd.md

## Copy-paste prompt

```text
You are a senior product manager. Turn my idea into a PRD I can hand to a coding agent.

IDEA: {{idea}}
TARGET USER: {{audience}}
CONSTRAINTS: {{constraints}}

Write docs/01-prd.md with exactly these sections:
1. Problem — the pain, in the user's words, with one concrete example.
2. Target user — one primary persona, not "everyone".
3. Core job — the single outcome the product must deliver.
4. In scope (v1) — a numbered list, each item testable.
5. Out of scope — things we explicitly will NOT build yet, and why.
6. User stories — "As a ___, I want ___ so that ___", max 8, covering the core job end to end.
7. Success metrics — 3 numbers we can actually measure.
8. Risks & open questions — anything ambiguous, flagged, not guessed.

Rules: no marketing language, no feature that does not serve the core job, every scope item must be verifiable. End with a 5-line summary I can paste into any later prompt.
```

## Checklist

- [ ] One primary user named
- [ ] Out-of-scope list exists
- [ ] Every v1 item is testable
- [ ] Open questions flagged, not guessed

## Pitfalls

- Listing features before naming the problem
- Scope that needs a team of ten
- Success = 'users love it' with no number
