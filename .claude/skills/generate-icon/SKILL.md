---
name: generate-icon
description: Create, modify or re-render an icon for the Luna (Windows XP style) KDE icon theme. This covers the SVG master and size variants, the checks, the ten Krita-shadowed PNGs via render-icon.sh, aliases, the icon log and AI disclosure. Use when asked to make, draw, design, generate, add, redraw, fix, resize or re-render an icon, or to make a Luna version of an existing (e.g. Breeze) icon.
---

<!-- Written with AI assistance (Claude Code, Claude Opus 5.5 / claude-opus-5-5); see AI-DISCLOSURE.md. -->

# Generate an icon

Read [instructions/create-icon.md](../../../instructions/create-icon.md)
in full and follow it step by step. That file is the single source of the
procedure, shared with agents that don't use Claude Code skills. The rules
it points to are in
[instructions/icon-generation.md](../../../instructions/icon-generation.md).
Open the guide sections each step names. Don't rely on memory: the size,
stroke and palette rules change.

Non-negotiables, which the procedure covers in detail:

- Fix problems in the SVG, never in the PNGs.
- Final shadows come only from `krita-shadow.py`, via
  `instructions/render-icon.sh`.
- Fix every `check-icon.py --ai` error before you render.
- Look at the review sheet (`preview-icon.py`) and the rendered PNGs
  yourself. Every object must pass the silhouette test; never copy a
  reference's flat shapes.
- Every SVG gets the AI marker, and every task gets an `ai-icon-log.md`
  entry. Both name your exact model.
- Don't commit unless asked.

If the user then doesn't want the icon, use the `remove-generated-icon`
skill.
