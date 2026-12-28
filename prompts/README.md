# The 15 VibeForge prompts

Run them in order. Each one reads the docs before it and writes the doc after it.

1. [PRD — Product Requirements](01-prd.md) — Turn a loose idea into a product plan an agent cannot misread: who it is for, what problem it solves, what is in scope, and what success looks like.
2. [Design — UI/UX Rules](02-design.md) — Fix the look and behaviour before code: one design direction, tokens, type, spacing, states, and the anti-patterns to avoid.
3. [Architecture — Stack & Structure](03-architecture.md) — Decide the tech stack, folder structure, and boundaries so the agent stops inventing a new structure every session.
4. [Database — Schema & Relations](04-database.md) — Model the data before screens: tables, relations, constraints, indexes, and what must never be stored.
5. [API — Endpoints & Contracts](05-api.md) — Define every endpoint as a contract — request, response, errors, auth — before either side is built.
6. [Agents — Rules & Guardrails](06-agents.md) — Write the standing orders for your AI agent: what it may do alone, what needs approval, and how it proves work is done.
7. [README — Project Overview](07-readme.md) — The front door: what it is, a screenshot, how to run it in 2 minutes, and where everything lives.
8. [Plan — Step-by-Step Build Order](08-plan.md) — Break the build into small, ordered, verifiable steps so each session finishes something real.
9. [Setup — Run It Locally](09-setup.md) — Make a fresh machine run the project: prerequisites, env, seed data, and the five errors everyone hits.
10. [Features — Implementation Guides](10-features.md) — One guide per feature: behaviour, edge cases, and acceptance tests, written before the code.
11. [Auth & Security](11-auth-security.md) — Login, roles, and the security checklist: sessions, permissions, secrets, and abuse resistance.
12. [MCP — Connect External Tools](12-mcp.md) — Connect the agent to real tools (database, GitHub, browser, payments) with least-privilege access.
13. [Integration — Payments & Third Parties](13-integration.md) — Wire payments, email, storage, and AI APIs with webhooks, retries, and cost caps — the parts that break at 2am.
14. [Testing — Prove It Works](14-testing.md) — A test plan the agent actually runs: unit, integration, end-to-end, mobile, and the pre-launch sweep.
15. [Debugging — When It Breaks](15-debugging.md) — A calm playbook: reproduce, isolate, read logs, fix the cause, add the regression test, write it down.
