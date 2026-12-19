# Agent instructions

> Written with AI assistance (Claude Code); see AI-DISCLOSURE.md.

KDE Plasma theme recreating the Windows XP "Luna" look (Plasma desktop
theme, Aurorae decorations, Kvantum, colour scheme and an icon theme).

## Icons

Before creating, editing, renaming or aliasing **any** icon, read and follow
[instructions/icon-generation.md](instructions/icon-generation.md) in full.
Verify your work with `python3 instructions/check-icon.py`.

Final PNG shadows are always made by `krita-shadow.py`. Run it headlessly
with `instructions/render-icon.sh`, which downloads Krita temporarily if
it isn't installed. Never imitate the shadow with another tool.

**Every** AI icon creation or modification (SVG, PNG, alias, rename, delete,
re-render) must be recorded in [instructions/ai-icon-log.md](instructions/ai-icon-log.md)
using its template, one entry per task, newest first, append-only. A task
isn't done until its entry exists.

## Disclosing AI usage (all changes, not only icons)

All AI usage in this repo must be disclosed. Follow
[AI-DISCLOSURE.md](AI-DISCLOSURE.md):

- **SVGs:** AI-touched SVGs carry the `<!-- AI: … -->` marker. Check it
  with `check-icon.py --ai`.
- **Other files:** AI-written or substantially AI-modified files get a
  "Written with AI assistance" line near the top and a row in
  `AI-DISCLOSURE.md`, in the same change.
- **Commits:** commits containing AI work end with a `Co-Authored-By:` or
  `Assisted-by:` trailer naming the tool and model.
- **Pull requests:** PR descriptions mention AI involvement.
- Never remove or weaken an existing disclosure.

- SVG sources: `icons-svg/` (organised by topic).
- Installed PNG theme: `home/dot-local/icons/Luna/<S>x<S>/<context>/` (ten sizes, generated, never hand-edited).
- Aliases are relative symlinks, never copies.
- Do not edit `index.theme` or `index_workaround.theme` unless adding a whole new context or size.
- Do not commit unless asked.
