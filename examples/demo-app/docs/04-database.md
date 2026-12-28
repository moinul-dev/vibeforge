# 04 · Database — Schema & Relations — DemoApp

> Model the data before screens: tables, relations, constraints, indexes, and what must never be stored.

**Idea:** A booking page for local tutors.  
**Audience:** parents in Dhaka  
**Stack:** boring, free-tier friendly  
**Constraints:** $0 launch budget

## Entities

_TODO: fill this in (see the prompt below)._

## Fields

_TODO: fill this in (see the prompt below)._

## Relations

_TODO: fill this in (see the prompt below)._

## Indexes

_TODO: fill this in (see the prompt below)._

## Access rules

_TODO: fill this in (see the prompt below)._

## Sensitive data

_TODO: fill this in (see the prompt below)._

## Migrations

_TODO: fill this in (see the prompt below)._

## Example rows

_TODO: fill this in (see the prompt below)._

## Checklist

- [ ] Delete behaviour per relation
- [ ] Access rules per entity
- [ ] Sensitive data named
- [ ] Indexes tied to queries

## Pitfalls to avoid

- Storing derived values that drift
- Plain-text secrets or tokens
- No owner column, then bolting on permissions later

## Ready-to-paste prompt

```text
You are a database designer. Read docs/01-prd.md and docs/03-architecture.md, then write docs/04-database.md.

Include:
1. Entities — every table/collection, one line on what one row means.
2. Fields — name, type, required?, default, constraints (unique, check, FK) for each entity.
3. Relations — cardinality and delete behaviour (cascade / restrict / soft-delete) for every link.
4. Indexes — which queries they serve; no index without a query.
5. Access rules — who can read/write each entity (owner, admin, public, nobody).
6. Sensitive data — what we store hashed/encrypted, what we never store at all.
7. Migrations — how schema changes ship without downtime; seed data for local dev.
8. Example rows — 2 realistic rows per core entity.

Rules: money as integer minor units, timestamps in UTC, IDs unguessable where exposed publicly, soft-delete only where recovery is a real requirement.
```
