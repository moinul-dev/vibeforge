# 02 · Design — UI/UX Rules — DemoApp

> Fix the look and behaviour before code: one design direction, tokens, type, spacing, states, and the anti-patterns to avoid.

**Idea:** A booking page for local tutors.  
**Audience:** parents in Dhaka  
**Stack:** boring, free-tier friendly  
**Constraints:** $0 launch budget

## Direction

_TODO: fill this in (see the prompt below)._

## Colour tokens

_TODO: fill this in (see the prompt below)._

## Typography

_TODO: fill this in (see the prompt below)._

## Layout

_TODO: fill this in (see the prompt below)._

## Components

_TODO: fill this in (see the prompt below)._

## Motion

_TODO: fill this in (see the prompt below)._

## Voice

_TODO: fill this in (see the prompt below)._

## Anti-patterns

_TODO: fill this in (see the prompt below)._

## Checklist

- [ ] One named direction
- [ ] Light + dark tokens with contrast
- [ ] All component states defined
- [ ] Anti-pattern list present

## Pitfalls to avoid

- Designing pages before tokens
- Dark mode as inverted light mode
- Emoji as icons

## Ready-to-paste prompt

```text
You are a senior product designer. Read docs/01-prd.md, then write docs/02-design.md.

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

Every rule must be checkable in a screenshot. No vague words like "modern" or "clean" without a concrete rule attached.
```
