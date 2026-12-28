# 12 · MCP — Connect External Tools — DemoApp

> Connect the agent to real tools (database, GitHub, browser, payments) with least-privilege access.

**Idea:** A booking page for local tutors.  
**Audience:** parents in Dhaka  
**Stack:** boring, free-tier friendly  
**Constraints:** $0 launch budget

## Connections

_TODO: fill this in (see the prompt below)._

## Guardrails

_TODO: fill this in (see the prompt below)._

## Verification

_TODO: fill this in (see the prompt below)._

## Fallbacks

_TODO: fill this in (see the prompt below)._

## Deliberately not connected

_TODO: fill this in (see the prompt below)._

## Checklist

- [ ] Read-only by default
- [ ] Narrowest scope per tool
- [ ] Verification read per connection
- [ ] Fallback = stop, never fake

## Pitfalls to avoid

- Full-access tokens for a read-only job
- Agent sending/spending through a tool unapproved
- Silent failure treated as success

## Ready-to-paste prompt

```text
Write docs/12-mcp.md: how this project's AI agent connects to external tools via MCP (Model Context Protocol) or equivalent tool APIs.

For each connection:
1. Tool + purpose — what job it does for this project.
2. Access level — read-only vs write; the narrowest scope that works.
3. Setup — server/command, config location, env vars needed (names only, never values).
4. Guardrails — what the agent must never do through this tool (delete, spend, send) without approval.
5. Verification — one harmless read that proves the connection works.
6. Fallback — what to do when the tool is down or rate-limited (stop and report; never fake the result).

Rules: one tool per job, read-only by default, credentials in host secret storage only, every write action logged. List tools you deliberately did NOT connect and why.
```
