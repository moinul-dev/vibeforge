# 13 · Integration — Payments & Third Parties

Wire payments, email, storage, and AI APIs with webhooks, retries, and cost caps — the parts that break at 2am.

**Inputs:** docs/01-prd.md, docs/05-api.md, Provider docs
**Outputs:** docs/13-integration.md

## Copy-paste prompt

```text
Write docs/13-integration.md for every third-party service this project depends on (payments, email, storage, AI APIs, analytics).

For each integration:
1. Purpose + provider + plan, and monthly cost at launch and at 10x usage.
2. Keys — env var names, where they are stored, test vs live mode switch.
3. Flow — the exact sequence (e.g. checkout → webhook → activation), with the source of truth named.
4. Webhooks — signature verification, idempotency key, replay handling, retry behaviour.
5. Failure modes — provider down, timeout, duplicate event, partial success: what the user sees and how state recovers.
6. Limits — rate limits, quotas, and a hard cost cap with the action when hit.
7. Sandbox test — how to prove it works without real money/data.
8. Exit plan — how hard it is to swap this provider later.

Rules: never trust the client to report payment success, never activate on redirect alone, log provider event IDs for support.
```

## Checklist

- [ ] Source of truth named
- [ ] Webhook signature + idempotency
- [ ] Cost cap with action
- [ ] Sandbox test path

## Pitfalls

- Activating on the success redirect
- Duplicate webhooks double-crediting
- Uncapped AI API spend
