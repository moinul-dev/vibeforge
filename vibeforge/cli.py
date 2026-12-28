"""VibeForge CLI: scaffold the 15 project docs, print prompts, check completeness."""
import argparse
import os
import re
import sys

from .phases import PHASES, BY_N, BY_SLUG

DOC_NAMES = {p["n"]: f"{p['n']:02d}-{p['slug']}.md" for p in PHASES}


def _fill(text, answers):
    for key, val in answers.items():
        text = text.replace("{{" + key + "}}", val)
    return text


def doc_template(phase, answers):
    lines = [
        f"# {phase['n']:02d} · {phase['title']} — {answers['name']}",
        "",
        f"> {phase['purpose']}",
        "",
        f"**Idea:** {answers['idea']}  ",
        f"**Audience:** {answers['audience']}  ",
        f"**Stack:** {answers['stack']}  ",
        f"**Constraints:** {answers['constraints']}",
        "",
    ]
    for section in phase["sections"]:
        lines += [f"## {section}", "", "_TODO: fill this in (see the prompt below)._", ""]
    lines += [
        "## Checklist",
        "",
    ]
    lines += [f"- [ ] {c}" for c in phase["checklist"]]
    lines += [
        "",
        "## Pitfalls to avoid",
        "",
    ]
    lines += [f"- {p}" for p in phase["pitfalls"]]
    lines += [
        "",
        "## Ready-to-paste prompt",
        "",
        "```text",
        _fill(phase["prompt"], answers),
        "```",
        "",
    ]
    return "\n".join(lines)


def agents_md(answers):
    return f"""# AGENTS.md — {answers['name']}

{answers['idea']} For: {answers['audience']}. Stack: {answers['stack']}.
Project docs live in `docs/` (01-prd … 15-debugging). Read the relevant
doc before changing that area; update the doc in the same commit.

## Commands
- Install: _TODO (docs/09-setup.md)_
- Run: _TODO_
- Test: _TODO (docs/14-testing.md)_
- Deploy: _TODO — approval required_

## Hard rules
- Never commit secrets; env var names only in .env.example.
- Never change pricing, payment, or auth logic without owner approval.
- Design-only changes stay design-only; drop no existing feature/content.
- Default-deny permissions; every query scoped to its owner.

## Definition of done
- Tests pass; mobile 360/390 + desktop checked; light and dark checked.
- Docs updated; secret scan clean; pushed to GitHub.

## When stuck
Stop and report what was tried. Never guess credentials, prices, or user data.
"""


def readme_md(answers):
    docs = "\n".join(
        f"- [{p['n']:02d} {p['title']}](docs/{DOC_NAMES[p['n']]}) — {p['purpose']}"
        for p in PHASES
    )
    return f"""# {answers['name']}

{answers['idea']}

For: {answers['audience']} · Stack: {answers['stack']}

## Quick start

See [docs/09-setup.md](docs/09-setup.md).

## Project docs (VibeForge 15)

{docs}

Scaffolded with [VibeForge](https://github.com/moinul-dev/vibeforge).
"""


def scaffold(out, answers, force=False):
    """Create docs/01..15, AGENTS.md, README.md, .env.example. Returns written paths."""
    written, skipped = [], []
    targets = {}
    for p in PHASES:
        targets[os.path.join(out, "docs", DOC_NAMES[p["n"]])] = doc_template(p, answers)
    targets[os.path.join(out, "AGENTS.md")] = agents_md(answers)
    targets[os.path.join(out, "README.md")] = readme_md(answers)
    targets[os.path.join(out, ".env.example")] = (
        "# Copy to .env and fill in. Never commit real values.\n"
        "# APP_ENV=development\n# DATABASE_URL=\n# SESSION_SECRET=\n"
    )
    for path, content in targets.items():
        if os.path.exists(path) and not force:
            skipped.append(path)
            continue
        os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(content)
        written.append(path)
    return written, skipped


def check(out):
    """Score doc completeness 0-100. Returns (score, rows)."""
    rows, total, got = [], 0, 0
    for p in PHASES:
        path = os.path.join(out, "docs", DOC_NAMES[p["n"]])
        total += 2
        if not os.path.exists(path):
            rows.append((p, "missing", 0))
            continue
        text = open(path, encoding="utf-8").read()
        todos = text.count("_TODO")
        filled = len([s for s in p["sections"] if f"## {s}" in text])
        if todos == 0 and filled == len(p["sections"]):
            rows.append((p, "complete", 2)); got += 2
        elif filled >= max(1, len(p["sections"]) // 2):
            rows.append((p, f"scaffolded ({todos} TODOs left)", 1)); got += 1
        else:
            rows.append((p, "thin", 0))
    score = round(100 * got / total) if total else 0
    return score, rows


def main(argv=None):
    ap = argparse.ArgumentParser(prog="vibeforge", description="VibeForge — the 15-prompt vibe-coding system.")
    sub = ap.add_subparsers(dest="cmd", required=True)

    init = sub.add_parser("init", help="scaffold docs/01-15 + AGENTS.md + README.md")
    init.add_argument("--name", required=True)
    init.add_argument("--idea", required=True)
    init.add_argument("--audience", default="early adopters")
    init.add_argument("--stack", default="boring, free-tier friendly")
    init.add_argument("--constraints", default="$0 launch budget")
    init.add_argument("--out", default=".")
    init.add_argument("--force", action="store_true", help="overwrite existing files")

    sub.add_parser("prompts", help="list the 15 prompt categories")
    pr = sub.add_parser("prompt", help="print one ready-to-paste prompt (number or slug)")
    pr.add_argument("which")
    pr.add_argument("--name", default="My Product")
    pr.add_argument("--idea", default="describe the idea here")
    pr.add_argument("--audience", default="early adopters")
    pr.add_argument("--stack", default="boring, free-tier friendly")
    pr.add_argument("--constraints", default="$0 launch budget")

    ck = sub.add_parser("check", help="score how complete docs/01-15 are")
    ck.add_argument("--out", default=".")

    args = ap.parse_args(argv)

    if args.cmd == "prompts":
        for p in PHASES:
            print(f"{p['n']:>2}. {p['slug']:<14} {p['title']}")
        return 0

    if args.cmd == "prompt":
        phase = BY_N.get(int(args.which)) if args.which.isdigit() else BY_SLUG.get(args.which)
        if not phase:
            print(f"unknown phase: {args.which} (try `vibeforge prompts`)", file=sys.stderr)
            return 2
        answers = {k: getattr(args, k) for k in ("name", "idea", "audience", "stack", "constraints")}
        print(_fill(phase["prompt"], answers))
        return 0

    if args.cmd == "init":
        answers = {k: getattr(args, k) for k in ("name", "idea", "audience", "stack", "constraints")}
        written, skipped = scaffold(args.out, answers, force=args.force)
        for path in written:
            print(f"  wrote {path}")
        for path in skipped:
            print(f"  kept existing {path} (use --force to overwrite)")
        print(f"\n{len(written)} files written. Next: open docs/01-prd.md, paste its prompt into your agent.")
        return 0

    if args.cmd == "check":
        score, rows = check(args.out)
        for p, status, _ in rows:
            mark = "OK " if status == "complete" else (".. " if status.startswith("scaffolded") else "!! ")
            print(f"{mark}{p['n']:>2}. {p['title']:<38} {status}")
        print(f"\nVibeForge docs score: {score}/100")
        return 0 if score >= 50 else 1

    return 2


if __name__ == "__main__":
    raise SystemExit(main())
