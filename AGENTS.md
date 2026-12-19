# Agent instructions

KDE Plasma theme recreating the Windows XP "Luna" look (Plasma desktop
theme, Aurorae decorations, Kvantum, colour scheme and an icon theme).

## Icons

Before creating, editing, renaming or aliasing **any** icon, read and follow
[instructions/icon-generation.md](instructions/icon-generation.md) in full.
Verify your work with `python3 instructions/check-icon.py`.

Final PNG shadows are always made by `krita-shadow.py`. Run it headlessly
with `instructions/render-icon.sh`, which downloads Krita temporarily if
it isn't installed. Never imitate the shadow with another tool.

- SVG sources: `icons-svg/` (organised by topic).
- Installed PNG theme: `home/dot-local/icons/Luna/<S>x<S>/<context>/` (ten sizes, generated, never hand-edited).
- Aliases are relative symlinks, never copies.
- Do not edit `index.theme` or `index_workaround.theme` unless adding a whole new context or size.
- Do not commit unless asked.
