"""The 15 VibeForge phases. Original content, written for this project."""

PHASES = [
    {
        "n": 1, "slug": "prd", "title": "PRD — Product Requirements",
        "purpose": "Turn a loose idea into a product plan an agent cannot misread: who it is for, what problem it solves, what is in scope, and what success looks like.",
        "inputs": ["One-paragraph idea", "Target user", "Any hard constraints (budget, deadline, platform)"],
        "outputs": ["docs/01-prd.md"],
        "prompt": """You are a senior product manager. Turn my idea into a PRD I can hand to a coding agent.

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

Rules: no marketing language, no feature that does not serve the core job, every scope item must be verifiable. End with a 5-line summary I can paste into any later prompt.""",
        "checklist": ["One primary user named", "Out-of-scope list exists", "Every v1 item is testable", "Open questions flagged, not guessed"],
        "pitfalls": ["Listing features before naming the problem", "Scope that needs a team of ten", "Success = 'users love it' with no number"],
        "sections": ["Problem", "Target user", "Core job", "In scope (v1)", "Out of scope", "User stories", "Success metrics", "Risks & open questions"],
    },
    {
        "n": 2, "slug": "design", "title": "Design — UI/UX Rules",
        "purpose": "Fix the look and behaviour before code: one design direction, tokens, type, spacing, states, and the anti-patterns to avoid.",
        "inputs": ["docs/01-prd.md", "Reference sites you like (and what exactly you like)", "Brand colours/fonts if any"],
        "outputs": ["docs/02-design.md"],
        "prompt": """You are a senior product designer. Read docs/01-prd.md, then write docs/02-design.md.

Commit to ONE design direction with a point of view (name it, e.g. "editorial broadsheet", "swiss poster", "darkroom"). Do not default to purple-blue gradients, Inter everywhere, or six identical rounded cards.

Include:
1. Direction — name, mood in 3 words, what it must never look like.
2. Colour tokens — CSS variables (--paper, --ink, --accent, --muted, --line) for light AND dark mode, with contrast ratios checked (body text >= 4.5:1).
3. Typography — display + body pairing, scale (sizes/weights/line-height), max line length.
4. Layout — grid, spacing scale, breakpoints (360 / 390 / 768 / 1280), max content width.
5. Components — buttons, inputs, cards, nav: shape, states (hover/focus/disabled/loading/error/empty).
6. Motion — what moves, duration, easing, and prefers-reduced-motion behaviour.
7. Voice — how UI copy sounds, with 3 example strings.
8. Anti-patterns — the generic-AI tells banned on this project.

Every rule must be checkable in a screenshot. No vague words like "modern" or "clean" without a concrete rule attached.""",
        "checklist": ["One named direction", "Light + dark tokens with contrast", "All component states defined", "Anti-pattern list present"],
        "pitfalls": ["Designing pages before tokens", "Dark mode as inverted light mode", "Emoji as icons"],
        "sections": ["Direction", "Colour tokens", "Typography", "Layout", "Components", "Motion", "Voice", "Anti-patterns"],
    },
    {
        "n": 3, "slug": "architecture", "title": "Architecture — Stack & Structure",
        "purpose": "Decide the tech stack, folder structure, and boundaries so the agent stops inventing a new structure every session.",
        "inputs": ["docs/01-prd.md", "docs/02-design.md", "Hosting/budget limits", "Team skills"],
        "outputs": ["docs/03-architecture.md"],
        "prompt": """You are a pragmatic software architect. Read docs/01-prd.md and docs/02-design.md, then write docs/03-architecture.md.

Decide and justify:
1. Stack — language, framework, database, hosting. Prefer boring, free-tier-friendly choices; state monthly cost at launch (target $0).
2. Folder structure — the full tree, with one line per folder saying what belongs there.
3. Boundaries — what talks to what; where business logic lives; what the frontend must never do directly.
4. Data flow — one request traced end to end for the core job.
5. Environments — local / preview / production, and how config differs.
6. Decisions log — each big choice, alternatives considered, why this one (ADR-lite, 3 lines each).
7. Scale triggers — the measurable point where we revisit each choice.

Rules: no microservices for a v1, no dependency without a stated reason, every choice reversible or flagged as not.""",
        "checklist": ["Cost at launch stated", "Folder tree complete", "Decisions logged with alternatives", "Scale triggers measurable"],
        "pitfalls": ["Choosing tech to learn, not to ship", "Structure that mirrors the framework tutorial, not the product", "No decision log — same debate every session"],
        "sections": ["Stack", "Folder structure", "Boundaries", "Data flow", "Environments", "Decisions log", "Scale triggers"],
    },
    {
        "n": 4, "slug": "database", "title": "Database — Schema & Relations",
        "purpose": "Model the data before screens: tables, relations, constraints, indexes, and what must never be stored.",
        "inputs": ["docs/01-prd.md", "docs/03-architecture.md"],
        "outputs": ["docs/04-database.md"],
        "prompt": """You are a database designer. Read docs/01-prd.md and docs/03-architecture.md, then write docs/04-database.md.

Include:
1. Entities — every table/collection, one line on what one row means.
2. Fields — name, type, required?, default, constraints (unique, check, FK) for each entity.
3. Relations — cardinality and delete behaviour (cascade / restrict / soft-delete) for every link.
4. Indexes — which queries they serve; no index without a query.
5. Access rules — who can read/write each entity (owner, admin, public, nobody).
6. Sensitive data — what we store hashed/encrypted, what we never store at all.
7. Migrations — how schema changes ship without downtime; seed data for local dev.
8. Example rows — 2 realistic rows per core entity.

Rules: money as integer minor units, timestamps in UTC, IDs unguessable where exposed publicly, soft-delete only where recovery is a real requirement.""",
        "checklist": ["Delete behaviour per relation", "Access rules per entity", "Sensitive data named", "Indexes tied to queries"],
        "pitfalls": ["Storing derived values that drift", "Plain-text secrets or tokens", "No owner column, then bolting on permissions later"],
        "sections": ["Entities", "Fields", "Relations", "Indexes", "Access rules", "Sensitive data", "Migrations", "Example rows"],
    },
    {
        "n": 5, "slug": "api", "title": "API — Endpoints & Contracts",
        "purpose": "Define every endpoint as a contract — request, response, errors, auth — before either side is built.",
        "inputs": ["docs/01-prd.md", "docs/04-database.md"],
        "outputs": ["docs/05-api.md"],
        "prompt": """You are an API designer. Read docs/01-prd.md and docs/04-database.md, then write docs/05-api.md.

For every endpoint:
- Method + path, one-line purpose
- Auth required? Which role?
- Request: params/body with types and validation rules
- Success response: status + exact JSON shape with an example
- Errors: every failure status with a stable error code and message shape
- Pagination / filtering / sorting where lists exist
- Rate limit and idempotency where writes can repeat

Also include: versioning rule, naming conventions, timestamp/ID formats, and a table mapping each user story from the PRD to the endpoints that serve it. Flag any endpoint with no user story — it probably should not exist.

Rules: errors are part of the contract, never leak stack traces or internal IDs, validate on the server even if the client already did.""",
        "checklist": ["Error shape defined once, used everywhere", "Every endpoint maps to a user story", "Auth per endpoint explicit", "Pagination on every list"],
        "pitfalls": ["200 with {error: ...} inside", "Different shapes for the same entity", "Trusting client-side validation"],
        "sections": ["Conventions", "Endpoints", "Error contract", "Auth matrix", "Story-to-endpoint map"],
    },
    {
        "n": 6, "slug": "agents", "title": "Agents — Rules & Guardrails",
        "purpose": "Write the standing orders for your AI agent: what it may do alone, what needs approval, and how it proves work is done.",
        "inputs": ["docs/01-prd.md … docs/05-api.md", "Your risk tolerance (spend, deploys, sends)"],
        "outputs": ["AGENTS.md", "docs/06-agents.md"],
        "prompt": """You are setting up guardrails for an AI coding agent on this project. Read docs/01–05, then write AGENTS.md (short, loaded every session) and docs/06-agents.md (the long version).

AGENTS.md must contain:
1. Project in 3 lines + where the docs live.
2. Commands — install, run, test, lint, build, deploy (exact, copy-pasteable).
3. Hard rules — never commit secrets, never delete data, never change pricing/payment/auth logic without approval, design-only changes stay design-only.
4. Approval gates — deploys, external sends, spending, schema migrations: what the agent may do alone vs must ask.
5. Definition of done — tests pass, mobile 360/390 checked, screenshot critiqued, docs updated, pushed.
6. Style — naming, file size limits, comment policy, commit message format.
7. When stuck — stop and report what was tried; never guess credentials, prices, or user data.

Keep AGENTS.md under 120 lines. Every rule must be enforceable, not aspirational.""",
        "checklist": ["Exact commands listed", "Approval gates explicit", "Definition of done checkable", "Under 120 lines"],
        "pitfalls": ["Rules so vague they cannot be broken ('write clean code')", "No deploy/spend gate", "Agent re-asking what the docs already answer"],
        "sections": ["Project summary", "Commands", "Hard rules", "Approval gates", "Definition of done", "Style", "When stuck"],
    },
    {
        "n": 7, "slug": "readme", "title": "README — Project Overview",
        "purpose": "The front door: what it is, a screenshot, how to run it in 2 minutes, and where everything lives.",
        "inputs": ["docs/01-prd.md", "docs/03-architecture.md", "Live URL if any"],
        "outputs": ["README.md"],
        "prompt": """Write README.md for this project from docs/01-prd.md and docs/03-architecture.md.

Structure:
1. Name + one-line promise (what it does, for whom) — no hype words.
2. Screenshot or demo link above the fold.
3. Features — the v1 scope as user-visible outcomes, not tech.
4. Quick start — clone, install, env, run: copy-pasteable, tested order, under 2 minutes.
5. Configuration — every env var, what it does, where to get it (never real values).
6. Project structure — folder map linking to docs/03-architecture.md.
7. Docs index — links to docs/01–15 with one line each.
8. Contributing + licence + support/contact.

Rules: a stranger must be able to run it without asking you anything; if a step needs an account or key, say so before the command, not after it fails.""",
        "checklist": ["Runs in under 2 minutes from README alone", "Env vars documented, no real values", "Screenshot/demo above fold", "Docs index complete"],
        "pitfalls": ["README that is only the framework boilerplate", "Setup steps in the wrong order", "Dead links to docs that do not exist"],
        "sections": ["Promise", "Screenshot / demo", "Features", "Quick start", "Configuration", "Project structure", "Docs index", "Licence"],
    },
    {
        "n": 8, "slug": "plan", "title": "Plan — Step-by-Step Build Order",
        "purpose": "Break the build into small, ordered, verifiable steps so each session finishes something real.",
        "inputs": ["docs/01–07"],
        "outputs": ["docs/08-plan.md"],
        "prompt": """You are a delivery lead. Read docs/01–07, then write docs/08-plan.md: the build order.

Rules for the plan:
1. Steps are small — each finishable and verifiable in one sitting.
2. Order by dependency and risk: walking skeleton first (one core-job path end to end), then widen.
3. Every step has: goal, files touched, how to verify (exact command or screenshot), and what 'done' looks like.
4. Mark milestones: M1 skeleton live, M2 core job complete, M3 polish + launch.
5. List what is deliberately postponed and the trigger to revisit it.
6. Note the riskiest step and a fallback if it fails.

No step may depend on a later step. If two steps can swap freely, say so. End with the first 3 steps expanded into ready-to-paste agent prompts.""",
        "checklist": ["Walking skeleton first", "Every step verifiable", "Milestones marked", "First 3 steps as ready prompts"],
        "pitfalls": ["Building all screens before any data flows", "Steps like 'build backend' with no verify", "Polish before the core job works"],
        "sections": ["Milestones", "Steps", "Postponed", "Riskiest step & fallback", "First 3 prompts"],
    },
    {
        "n": 9, "slug": "setup", "title": "Setup — Run It Locally",
        "purpose": "Make a fresh machine run the project: prerequisites, env, seed data, and the five errors everyone hits.",
        "inputs": ["docs/03-architecture.md", "README.md"],
        "outputs": ["docs/09-setup.md", ".env.example"],
        "prompt": """Write docs/09-setup.md and .env.example so a new machine runs this project first try.

Include:
1. Prerequisites — exact versions (runtime, package manager, database) and how to check each.
2. Install — commands in order, with expected output for the slow steps.
3. Environment — every variable in .env.example with a comment: purpose, example format, where to obtain it. No real secrets, ever.
4. Database — create, migrate, seed commands; how to reset to a clean state.
5. Run — dev server, worker, and any second process; ports used.
6. Verify — the one URL/command that proves it works, and what success looks like.
7. Troubleshooting — the 5 most likely errors with exact fixes (port in use, missing env, migration drift, CORS, auth callback).

Test the sequence mentally from an empty folder. Any step needing a paid account must say so up front with the free alternative.""",
        "checklist": ["Versions pinned", ".env.example complete, no secrets", "Reset-to-clean command exists", "5 errors with fixes"],
        "pitfalls": ["'Works on my machine' env values", "Seed data that only exists in production", "Undocumented second process"],
        "sections": ["Prerequisites", "Install", "Environment", "Database", "Run", "Verify", "Troubleshooting"],
    },
    {
        "n": 10, "slug": "features", "title": "Features — Implementation Guides",
        "purpose": "One guide per feature: behaviour, edge cases, and acceptance tests, written before the code.",
        "inputs": ["docs/01-prd.md user stories", "docs/05-api.md"],
        "outputs": ["docs/10-features.md"],
        "prompt": """Read the user stories in docs/01-prd.md and the contracts in docs/05-api.md. Write docs/10-features.md with one section per feature.

Each feature section:
1. Story — the user story it serves.
2. Happy path — numbered steps from entry to success.
3. States — loading, empty, error, success: what the user sees in each.
4. Edge cases — empty input, huge input, double-submit, offline, expired session, permission denied.
5. Rules — validation, limits, and business rules with exact numbers.
6. Acceptance tests — given/when/then, at least one per edge case.
7. Out of scope for this feature — tempting extras we refuse for now.

Rules: if a behaviour is not written here, the agent must ask, not invent. Numbers beat adjectives: 'max 5 items' not 'a few items'.""",
        "checklist": ["All four states per feature", "Edge cases enumerated", "Acceptance test per edge case", "Exact numbers, no adjectives"],
        "pitfalls": ["Only the happy path specified", "Double-submit creating duplicates", "Error states designed after launch complaints"],
        "sections": ["Feature index", "Per-feature guides", "Acceptance tests"],
    },
    {
        "n": 11, "slug": "auth-security", "title": "Auth & Security",
        "purpose": "Login, roles, and the security checklist: sessions, permissions, secrets, and abuse resistance.",
        "inputs": ["docs/04-database.md access rules", "docs/05-api.md auth matrix"],
        "outputs": ["docs/11-auth-security.md"],
        "prompt": """You are a security-minded engineer. Read docs/04-database.md and docs/05-api.md, then write docs/11-auth-security.md.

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

Rules: never roll your own crypto, never log tokens/passwords, every admin surface needs its own gate. Flag anything that needs a human decision instead of deciding silently.""",
        "checklist": ["Default deny permissions", "IDOR test listed", "Secrets location + rotation", "Pre-launch checklist verifiable"],
        "pitfalls": ["Admin page protected only by an obscure URL", "Tokens in localStorage without thought", "Rate limits added after the first abuse bill"],
        "sections": ["Identity", "Roles & permissions", "Ownership checks", "Secrets", "Input safety", "Abuse", "Privacy", "Headers & transport", "Pre-launch checklist"],
    },
    {
        "n": 12, "slug": "mcp", "title": "MCP — Connect External Tools",
        "purpose": "Connect the agent to real tools (database, GitHub, browser, payments) with least-privilege access.",
        "inputs": ["docs/03-architecture.md", "Tools you actually use"],
        "outputs": ["docs/12-mcp.md"],
        "prompt": """Write docs/12-mcp.md: how this project's AI agent connects to external tools via MCP (Model Context Protocol) or equivalent tool APIs.

For each connection:
1. Tool + purpose — what job it does for this project.
2. Access level — read-only vs write; the narrowest scope that works.
3. Setup — server/command, config location, env vars needed (names only, never values).
4. Guardrails — what the agent must never do through this tool (delete, spend, send) without approval.
5. Verification — one harmless read that proves the connection works.
6. Fallback — what to do when the tool is down or rate-limited (stop and report; never fake the result).

Rules: one tool per job, read-only by default, credentials in host secret storage only, every write action logged. List tools you deliberately did NOT connect and why.""",
        "checklist": ["Read-only by default", "Narrowest scope per tool", "Verification read per connection", "Fallback = stop, never fake"],
        "pitfalls": ["Full-access tokens for a read-only job", "Agent sending/spending through a tool unapproved", "Silent failure treated as success"],
        "sections": ["Connections", "Guardrails", "Verification", "Fallbacks", "Deliberately not connected"],
    },
    {
        "n": 13, "slug": "integration", "title": "Integration — Payments & Third Parties",
        "purpose": "Wire payments, email, storage, and AI APIs with webhooks, retries, and cost caps — the parts that break at 2am.",
        "inputs": ["docs/01-prd.md", "docs/05-api.md", "Provider docs"],
        "outputs": ["docs/13-integration.md"],
        "prompt": """Write docs/13-integration.md for every third-party service this project depends on (payments, email, storage, AI APIs, analytics).

For each integration:
1. Purpose + provider + plan, and monthly cost at launch and at 10x usage.
2. Keys — env var names, where they are stored, test vs live mode switch.
3. Flow — the exact sequence (e.g. checkout → webhook → activation), with the source of truth named.
4. Webhooks — signature verification, idempotency key, replay handling, retry behaviour.
5. Failure modes — provider down, timeout, duplicate event, partial success: what the user sees and how state recovers.
6. Limits — rate limits, quotas, and a hard cost cap with the action when hit.
7. Sandbox test — how to prove it works without real money/data.
8. Exit plan — how hard it is to swap this provider later.

Rules: never trust the client to report payment success, never activate on redirect alone, log provider event IDs for support.""",
        "checklist": ["Source of truth named", "Webhook signature + idempotency", "Cost cap with action", "Sandbox test path"],
        "pitfalls": ["Activating on the success redirect", "Duplicate webhooks double-crediting", "Uncapped AI API spend"],
        "sections": ["Integrations", "Webhooks", "Failure modes", "Limits & cost caps", "Sandbox tests", "Exit plans"],
    },
    {
        "n": 14, "slug": "testing", "title": "Testing — Prove It Works",
        "purpose": "A test plan the agent actually runs: unit, integration, end-to-end, mobile, and the pre-launch sweep.",
        "inputs": ["docs/10-features.md acceptance tests", "docs/11-auth-security.md checklist"],
        "outputs": ["docs/14-testing.md"],
        "prompt": """Write docs/14-testing.md: the testing strategy for this project.

Include:
1. Pyramid — what is unit, integration, and end-to-end here, with example test names from real features.
2. Coverage targets — the critical paths that must be tested (core job, auth, payment, permissions), not a vanity percentage.
3. Test data — fixtures/seeds, how tests stay isolated and repeatable.
4. Commands — exact commands for each layer, and the one command that runs everything.
5. Manual QA — mobile 360/390 + desktop screenshot checklist, light/dark, slow-network, empty/error states.
6. Regression rule — every bug gets a failing test before its fix.
7. CI — what runs on every push; a red build blocks deploy.
8. Pre-launch sweep — the final checklist with owners and evidence (screenshot/log) per item.

Rules: a feature is not done because it rendered once; it is done when its acceptance tests pass and the states were seen with eyes.""",
        "checklist": ["Critical paths named", "One command runs everything", "Mobile + dark QA listed", "Bug → test-first rule"],
        "pitfalls": ["Testing only the happy path", "Flaky tests everyone ignores", "No test for permissions/ownership"],
        "sections": ["Pyramid", "Critical paths", "Test data", "Commands", "Manual QA", "Regression rule", "CI", "Pre-launch sweep"],
    },
    {
        "n": 15, "slug": "debugging", "title": "Debugging — When It Breaks",
        "purpose": "A calm playbook: reproduce, isolate, read logs, fix the cause, add the regression test, write it down.",
        "inputs": ["docs/09-setup.md troubleshooting", "Where logs live"],
        "outputs": ["docs/15-debugging.md"],
        "prompt": """Write docs/15-debugging.md: the debugging playbook for this project.

Include:
1. First 10 minutes — reproduce reliably, note exact input/state, check recent changes, read the actual error.
2. Where logs live — app, database, provider dashboards, browser console; what to search for.
3. Isolate — bisect by layer (UI → API → DB → provider); one hypothesis at a time, stated before testing.
4. Common failures — table: symptom → likely cause → check → fix (auth loops, CORS, migration drift, webhook misses, cache staleness, env mismatch).
5. Fix rules — fix the cause not the symptom, smallest change, no unrelated refactors in a hotfix.
6. Regression — failing test first, then fix, then full suite.
7. Incident notes — template: what broke, impact, root cause, fix, prevention; stored where.
8. Escalation — when to stop and ask a human, and what evidence to bring.

Rules: never 'fix' by retrying blindly, never edit production data without a backup and a written plan, never declare fixed without reproducing the original failure first.""",
        "checklist": ["Reproduce before fixing", "Symptom→cause table", "Regression test rule", "Incident template"],
        "pitfalls": ["Changing three things at once", "Fixing the symptom, shipping the cause", "No written note — same bug next month"],
        "sections": ["First 10 minutes", "Where logs live", "Isolate", "Common failures", "Fix rules", "Regression", "Incident notes", "Escalation"],
    },
]

BY_SLUG = {p["slug"]: p for p in PHASES}
BY_N = {p["n"]: p for p in PHASES}
