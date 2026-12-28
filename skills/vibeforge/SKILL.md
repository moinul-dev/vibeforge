---
name: vibeforge
description: Build a product with an AI coding agent without wrecking it. Use when starting a new project, planning an MVP, or when vibe-coded work keeps breaking — runs the 15 phases (PRD, design, architecture, database, API, agents, README, plan, setup, features, auth/security, MCP, integration, testing, debugging) as ordered docs before and during the build.
---

# VibeForge — the 15-prompt vibe-coding system

Vibe coding breaks when the agent has to guess. VibeForge removes the
guessing: 15 short documents, written in order, each one feeding the next.
Code comes after phase 8, not before phase 1.

## How to run it

1. Ask for: product name, one-paragraph idea, target user, stack
   preference, constraints (budget/deadline/platform).
2. Scaffold if the CLI is available:
   `python -m vibeforge init --name "..." --idea "..." --audience "..."`
   Otherwise create `docs/01-prd.md` … `docs/15-debugging.md` yourself.
3. Work the phases **in order**. For each phase, read its reference file
   in `references/`, follow its prompt, write the output doc, and check
   its checklist before moving on.
4. Phases 1–8 are planning. Do not write product code until the plan
   (phase 8) exists and its first step is a walking skeleton.
5. Phases 9–15 run alongside the build: setup when scaffolding, features
   before each feature, auth/security before any login ships, testing
   before calling anything done, debugging when it breaks.
6. Keep `AGENTS.md` (phase 6) short and loaded every session.
7. Verify with `python -m vibeforge check` — aim for 100/100 docs
   before launch.

## Phase map

| # | Phase | Output |
|---|-------|--------|
| 1 | PRD | docs/01-prd.md |
| 2 | Design | docs/02-design.md |
| 3 | Architecture | docs/03-architecture.md |
| 4 | Database | docs/04-database.md |
| 5 | API | docs/05-api.md |
| 6 | Agents | AGENTS.md + docs/06-agents.md |
| 7 | README | README.md |
| 8 | Plan | docs/08-plan.md |
| 9 | Setup | docs/09-setup.md + .env.example |
| 10 | Features | docs/10-features.md |
| 11 | Auth & Security | docs/11-auth-security.md |
| 12 | MCP | docs/12-mcp.md |
| 13 | Integration | docs/13-integration.md |
| 14 | Testing | docs/14-testing.md |
| 15 | Debugging | docs/15-debugging.md |

## Hard rules

- Never skip PRD/design/architecture to "just start coding" — that is
  exactly how vibe-coded projects get wrecked.
- Every doc ends with its checklist checked, or the unchecked items
  reported honestly.
- Numbers beat adjectives; testable beats vague; flagged questions beat
  silent guesses.
- Secrets never enter docs, git, or chat — env var names only.
- A phase is done when its output doc exists and passes its checklist,
  not when it was discussed.
