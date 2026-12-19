# Agent instructions

> Written with AI assistance (Claude Code, Claude Opus 5.5 / claude-opus-5-5); see AI-DISCLOSURE.md.

KDE Plasma theme recreating the Windows XP "Luna" look (Plasma desktop
theme, Aurorae decorations, Kvantum, colour scheme and an icon theme).

## Icons

Before creating, editing, renaming or aliasing **any** icon, read and follow
[instructions/icon-generation.md](instructions/icon-generation.md) in full.
Verify your work with `python3 instructions/check-icon.py`.

To **remove** a generated icon, follow
[.claude/skills/remove-generated-icon/SKILL.md](.claude/skills/remove-generated-icon/SKILL.md)
(Claude Code loads it as the `remove-generated-icon` skill; other agents read
the file). It uses `instructions/remove-icon.sh`, which is a dry run unless
given `--delete`.

Final PNG shadows are always made by `krita-shadow.py`. Run it headlessly
with `instructions/render-icon.sh`, which downloads Krita temporarily if
it isn't installed. Never imitate the shadow with another tool.

**Every** AI icon creation or modification (SVG, PNG, alias, rename, delete,
re-render) must be recorded in [instructions/ai-icon-log.md](instructions/ai-icon-log.md)
using its template, one entry per task, newest first, append-only (except
when removing a never-committed icon: see the removal skill). A task
isn't done until its entry exists.

## Disclosing AI usage (all changes, not only icons)

All AI usage in this repo must be disclosed, **always naming the tool and
the exact model** (product name and ID, e.g. `Claude Opus 5.5 /
claude-opus-5-5`; "local model" is not enough). Follow
[AI-DISCLOSURE.md](AI-DISCLOSURE.md):

- **SVGs:** AI-touched SVGs carry the `<!-- AI: … -->` marker. Check it
  with `check-icon.py --ai`.
- **Other files:** AI-written or substantially AI-modified files get a
  "Written with AI assistance (<tool>, <model>)" line near the top and a
  row in `AI-DISCLOSURE.md`, in the same change.
- **Commits:** commits containing AI work end with a `Co-Authored-By:` or
  `Assisted-by:` trailer naming the tool and model.
- **Pull requests:** PR descriptions mention AI involvement, with tool
  and model.
- Never remove or weaken an existing disclosure. The only exception is an
  icon whose files were never committed and is being removed, which is
  treated as never created.

- SVG sources: `icons-svg/` (organised by topic).
- Installed PNG theme: `home/dot-local/icons/Luna/<S>x<S>/<context>/` (ten sizes, generated, never hand-edited).
- Aliases are relative symlinks, never copies.
- Do not edit `index.theme` or `index_workaround.theme` unless adding a whole new context or size.
- Do not commit unless asked.
