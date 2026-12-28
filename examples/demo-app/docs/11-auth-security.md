# 11 · Auth & Security — DemoApp

> Login, roles, and the security checklist: sessions, permissions, secrets, and abuse resistance.

**Idea:** A booking page for local tutors.  
**Audience:** parents in Dhaka  
**Stack:** boring, free-tier friendly  
**Constraints:** $0 launch budget

## Identity

_TODO: fill this in (see the prompt below)._

## Roles & permissions

_TODO: fill this in (see the prompt below)._

## Ownership checks

_TODO: fill this in (see the prompt below)._

## Secrets

_TODO: fill this in (see the prompt below)._

## Input safety

_TODO: fill this in (see the prompt below)._

## Abuse

_TODO: fill this in (see the prompt below)._

## Privacy

_TODO: fill this in (see the prompt below)._

## Headers & transport

_TODO: fill this in (see the prompt below)._

## Pre-launch checklist

_TODO: fill this in (see the prompt below)._

## Checklist

- [ ] Default deny permissions
- [ ] IDOR test listed
- [ ] Secrets location + rotation
- [ ] Pre-launch checklist verifiable

## Pitfalls to avoid

- Admin page protected only by an obscure URL
- Tokens in localStorage without thought
- Rate limits added after the first abuse bill

## Ready-to-paste prompt

```text
You are a security-minded engineer. Read docs/04-database.md and docs/05-api.md, then write docs/11-auth-security.md.

Cover:
1. Identity — sign-up/login methods, password rules, hashing, reset flow, session lifetime and storage.
2. Roles & permissions — role table mapped to the API auth matrix; default deny.
3. Ownership checks — every query scoped to the owner; ID-guessing (IDOR) explicitly tested.
4. Secrets — where they live (host env / secret store), rotation, what never enters git or chat.
5. Input safety — validation, output encoding, SQL/parameterisation, file-upload rules.
6. Abuse — rate limits, brute-force lockout, spam controls, cost caps on paid APIs.
7. Privacy — data collected, retention, deletion path, export path.
8. Headers & transport — HTTPS, security headers, CORS allowlist, cookie flags.
9. Pre-launch checklist — each item verifiable, with the test that proves it.

Rules: never roll your own crypto, never log tokens/passwords, every admin surface needs its own gate. Flag anything that needs a human decision instead of deciding silently.
```
