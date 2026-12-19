# AI usage disclosure

This repository is a hand-made KDE Plasma theme. Some parts of it were
written or generated with AI tools. This file lists **every** use of AI in
the repository and the rules that keep that list complete.

If something here is missing or wrong, that is a bug. Please open an issue.

## Summary

| Area | AI involvement |
|---|---|
| Plasma theme, Aurorae, Kvantum, colour scheme, look-and-feel, plasmoids | None |
| Icons (`icons-svg/`, `home/dot-local/icons/Luna/`) | None so far. Every AI-made or AI-modified icon is listed in [instructions/ai-icon-log.md](instructions/ai-icon-log.md). |
| Agent instructions and icon tooling | AI-written, directed and reviewed by the maintainer (see below). |
| `external-docs/` | Third-party reference material (Microsoft Learn, *Creating Windows XP Icons*). Not AI-authored. Copyright remains with its owner. |

## AI-authored files

All of these were written by AI coding agents (Claude Code) at the
maintainer's request, then reviewed by the maintainer.

| File | What the AI did |
|---|---|
| `AGENTS.md`, `CLAUDE.md` | Written by AI: entry point for AI agents. |
| `AI-DISCLOSURE.md` | Written by AI: this file. |
| `instructions/icon-generation.md` | Written by AI, then revised by AI after checking it against the repository's scripts, `.asl` styles and existing icons. |
| `instructions/luna-icons.gpl` | Written by AI: Inkscape palette combining the XP colours with neutrals and extras measured from the existing icons. |
| `instructions/windows-xp-icon-palette.gpl` | Written by AI, transcribing Microsoft's published palette (Figure 6 of the guide). |
| `instructions/check-icon.py` | Written by AI: icon verification script. |
| `instructions/render-icon.sh`, `instructions/krita_shadow_runner.py` | Written by AI: headless wrapper around the maintainer's `krita-shadow.py`, which itself is unchanged and human-written. |
| `instructions/ai-icon-log.md` | Template written by AI. Entries are written by the agents that make icon changes. |
| `README.md` | AI added the note pointing agents to `instructions/icon-generation.md` and the "AI usage" section. The rest is human-written. |

## Commits

| Commit | Note |
|---|---|
| `47a058f` "Initial AI instructions" | Contains the AI-authored files above. It was made before the trailer rule below existed, so it carries no AI trailer. |

From now on, AI involvement is visible in the commit itself (see the rules
below).

## Rules for all future AI use

These apply to every contributor and every AI tool, not only to icons.

1. **Commit trailer.** Every commit that contains AI-written or
   AI-generated content ends with a trailer naming the tool and model, for
   example:

   ```text
   Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
   ```

   or, for other tools, `Assisted-by: <tool> (<model>)`.
2. **This file.** Any new AI-authored or substantially AI-modified file
   other than an icon is added to the table of AI-authored files in the
   same change. Icons are logged in `instructions/ai-icon-log.md` instead
   (rule 3).
3. **Icons.** Every AI icon creation, modification, re-render, alias,
   rename or deletion gets an entry in
   [instructions/ai-icon-log.md](instructions/ai-icon-log.md). Every SVG an
   AI creates or edits carries the marker comment described in
   [instructions/icon-generation.md](instructions/icon-generation.md)
   section 11.
4. **In-file marker.** AI-authored scripts and documents state it near
   the top, for example `Written with AI assistance (Claude Code); see
   AI-DISCLOSURE.md`.
5. **Pull requests** that include AI work say so in the description.
6. Never remove or soften an existing disclosure. If a file is later
   fully rewritten by a human, add a note to the table rather than
   deleting the row.
