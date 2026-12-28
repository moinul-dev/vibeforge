<p align="center">
  <img src="assets/banner.svg" alt="VibeForge — the 15-prompt vibe-coding system" width="100%">
</p>

<p align="center">
  <img src="https://img.shields.io/badge/licence-MIT-d9480f" alt="MIT">
  <img src="https://img.shields.io/badge/dependencies-zero-16324f" alt="Zero dependencies">
  <img src="https://img.shields.io/badge/works_with-Claude_Code_·_Codex_·_Cursor-16324f" alt="Works with Claude Code, Codex, Cursor">
</p>

# VibeForge

**Vibe coding wrecks projects when the agent has to guess.** You say
"build me an app", the agent invents scope, structure, design, and
security rules mid-session — and three days later nothing fits together.

VibeForge removes the guessing. It is **15 ordered prompts**, each one
writing the document the next one reads:

| # | Phase | Decides |
|---|-------|---------|
| 1 | [PRD](prompts/01-prd.md) | Who it is for, core job, in/out of scope |
| 2 | [Design](prompts/02-design.md) | One direction, tokens, light + dark, states |
| 3 | [Architecture](prompts/03-architecture.md) | Stack, folder structure, boundaries, cost |
| 4 | [Database](prompts/04-database.md) | Schema, relations, access rules |
| 5 | [API](prompts/05-api.md) | Endpoints as contracts, errors included |
| 6 | [Agents](prompts/06-agents.md) | AGENTS.md guardrails + approval gates |
| 7 | [README](prompts/07-readme.md) | The front door, 2-minute quick start |
| 8 | [Plan](prompts/08-plan.md) | Small verifiable steps, skeleton first |
| 9 | [Setup](prompts/09-setup.md) | Fresh machine runs it first try |
| 10 | [Features](prompts/10-features.md) | Behaviour, edge cases, acceptance tests |
| 11 | [Auth & Security](prompts/11-auth-security.md) | Roles, ownership, secrets, abuse |
| 12 | [MCP](prompts/12-mcp.md) | Tool connections, least privilege |
| 13 | [Integration](prompts/13-integration.md) | Payments, webhooks, cost caps |
| 14 | [Testing](prompts/14-testing.md) | Critical paths, mobile QA, CI |
| 15 | [Debugging](prompts/15-debugging.md) | Reproduce → isolate → fix → regression test |

Phases 1–8 are planning. Code starts at phase 8's first step — not
before phase 1. That single rule prevents most vibe-coding wreckage.

## Three ways to use it

**1. Copy-paste prompts.** Open any file in [`prompts/`](prompts/),
copy the prompt block, paste into Claude Code / Codex / Cursor.

**2. Agent skill.** Copy [`skills/vibeforge/`](skills/vibeforge/) into
your agent's skills folder. The master `SKILL.md` runs the 15 phases in
order, with a reference file per phase.

**3. Scaffolding CLI.** Zero dependencies, Python 3.9+:

```bash
git clone https://github.com/moinul-dev/vibeforge
cd vibeforge
python -m vibeforge init \
  --name "My Product" \
  --idea "A booking page for local tutors" \
  --audience "parents in Dhaka" \
  --out ../my-project
python -m vibeforge check --out ../my-project
```

`init` writes `docs/01-prd.md` … `docs/15-debugging.md`, `AGENTS.md`,
`README.md`, and `.env.example` — every doc carrying its checklist,
pitfalls, and ready-to-paste prompt with your answers filled in.
Existing files are kept unless you pass `--force`.

`check` scores your docs 0–100: scaffolded docs score 50, filled docs
score 100. Launch when the evidence says so, not when the vibes do.

```bash
python -m vibeforge prompts          # list the 15
python -m vibeforge prompt 11        # print the auth/security prompt
python -m vibeforge prompt debugging # slug works too
```

## Showcase

**[vibeforge.moinulstudio.xyz](https://vibeforge.moinulstudio.xyz)** —
browse every phase, copy any prompt, build your scaffold command.
Light + dark, blueprint drafting-table identity.

## Honest limits

VibeForge will not make a bad idea good, and no prompt pack ships your
product for you. What it stops is the most common failure: an agent
inventing scope, structure, and security rules mid-session. Decisions
on paper, in order, checked off one by one.

## Family

Built by [Moinul Studio](https://moinulstudio.xyz) alongside
[HumanForge](https://github.com/moinul-dev/humanforge) (anti-AI-look
design), [ZeroShip](https://github.com/moinul-dev/zeroship) ($0
shipping), and [MotionForge](https://motionforge.moinulstudio.xyz)
(animated design prompts).

## Licence

MIT. Use it, fork it, sell what you build with it.
