# 05 · API — Endpoints & Contracts — DemoApp

> Define every endpoint as a contract — request, response, errors, auth — before either side is built.

**Idea:** A booking page for local tutors.  
**Audience:** parents in Dhaka  
**Stack:** boring, free-tier friendly  
**Constraints:** $0 launch budget

## Conventions

_TODO: fill this in (see the prompt below)._

## Endpoints

_TODO: fill this in (see the prompt below)._

## Error contract

_TODO: fill this in (see the prompt below)._

## Auth matrix

_TODO: fill this in (see the prompt below)._

## Story-to-endpoint map

_TODO: fill this in (see the prompt below)._

## Checklist

- [ ] Error shape defined once, used everywhere
- [ ] Every endpoint maps to a user story
- [ ] Auth per endpoint explicit
- [ ] Pagination on every list

## Pitfalls to avoid

- 200 with {error: ...} inside
- Different shapes for the same entity
- Trusting client-side validation

## Ready-to-paste prompt

```text
You are an API designer. Read docs/01-prd.md and docs/04-database.md, then write docs/05-api.md.

For every endpoint:
- Method + path, one-line purpose
- Auth required? Which role?
- Request: params/body with types and validation rules
- Success response: status + exact JSON shape with an example
- Errors: every failure status with a stable error code and message shape
- Pagination / filtering / sorting where lists exist
- Rate limit and idempotency where writes can repeat

Also include: versioning rule, naming conventions, timestamp/ID formats, and a table mapping each user story from the PRD to the endpoints that serve it. Flag any endpoint with no user story — it probably should not exist.

Rules: errors are part of the contract, never leak stack traces or internal IDs, validate on the server even if the client already did.
```
