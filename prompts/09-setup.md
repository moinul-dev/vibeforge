# 09 · Setup — Run It Locally

Make a fresh machine run the project: prerequisites, env, seed data, and the five errors everyone hits.

**Inputs:** docs/03-architecture.md, README.md
**Outputs:** docs/09-setup.md, .env.example

## Copy-paste prompt

```text
Write docs/09-setup.md and .env.example so a new machine runs this project first try.

Include:
1. Prerequisites — exact versions (runtime, package manager, database) and how to check each.
2. Install — commands in order, with expected output for the slow steps.
3. Environment — every variable in .env.example with a comment: purpose, example format, where to obtain it. No real secrets, ever.
4. Database — create, migrate, seed commands; how to reset to a clean state.
5. Run — dev server, worker, and any second process; ports used.
6. Verify — the one URL/command that proves it works, and what success looks like.
7. Troubleshooting — the 5 most likely errors with exact fixes (port in use, missing env, migration drift, CORS, auth callback).

Test the sequence mentally from an empty folder. Any step needing a paid account must say so up front with the free alternative.
```

## Checklist

- [ ] Versions pinned
- [ ] .env.example complete, no secrets
- [ ] Reset-to-clean command exists
- [ ] 5 errors with fixes

## Pitfalls

- 'Works on my machine' env values
- Seed data that only exists in production
- Undocumented second process
