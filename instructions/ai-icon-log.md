# AI icon log

> Template written with AI assistance (Claude Code); see [AI-DISCLOSURE.md](../AI-DISCLOSURE.md).

Every icon that an AI agent creates, modifies, re-renders, aliases, renames or
deletes is recorded here, **one entry per task, newest first**. This file is
append-only. Never edit or remove earlier entries. If an earlier entry was
wrong, add a new entry that corrects it.

The full requirements are in
[icon-generation.md, section 11](icon-generation.md#11-log-the-change-in-ai-icon-logmd).

## Entry template

Copy this block to the top of the "Entries" section below and fill it in.
Write "none" rather than deleting a line.

```markdown
### YYYY-MM-DD — <context>/<icon-name>[, …] — <new | modified | re-rendered | alias | renamed | deleted>

- **Agent:** <tool and model, e.g. Claude Code / claude-opus-5-5>
- **Requested by / request:** <who asked, and a one-line summary of the request>
- **Concept:** <metaphor, objects (≤3), perspective, and why>
- **Based on:** <existing SVGs or parts reused, or "drawn from scratch">
- **SVG:** <icons-svg/… paths created or changed, incl. .<S>.svg variants and why each exists>
- **PNGs:** <icon names rendered (10 sizes each)> · shadow <navy | black | none> · Krita <found at … | temporarily downloaded <version>>
- **Aliases:** <alias.png -> target.png, …, or none>
- **Verification:** <check-icon.py result: errors/warnings, and how the warnings were judged; sizes previewed>
- **Deviations:** <every deviation from icon-generation.md and why, or none>
- **Open issues:** <anything left for a human, or none>
```

## Entries

<!-- New entries go directly below this line, newest first. -->

### 2026-12-19 — status/weather-clear — new

- **Agent:** LM Studio Bionic (local model)
- **Requested by / request:** User asked to generate an icon based on `/usr/share/icons/breeze/applets/48/weather-clear.svg`.
- **Concept:** A single straight-on sun: a radial-gradient disc with eight tapered rays, instantly recognisable as clear weather and readable at 16 px. The Breeze source is only a plain yellow disc; the Luna version adds the XP-style gradient volume, dark outline and rays.
- **Based on:** Drawn from scratch, following the palette and style of `instructions/icon-generation.md` and existing status icons. No existing weather/sun SVG in the repo to reuse.
- **SVG:** `icons-svg/status/weather/weather-clear.svg` (48×48 master) and `icons-svg/status/weather/weather-clear.16.svg` (smaller disc, longer/bolder rays, two gradient stops, no highlight — the downscaled master lost the rays). Both carry the AI disclosure marker.
- **PNGs:** `status/weather-clear` rendered at all ten sizes (512…16) · shadow navy (`shadow-alt`, default) · Krita found locally under `$HOME/Λήψεις/` (krita 5.2.11/5.3.5 AppImages; `render-icon.sh` used it, no download needed)
- **Aliases:** none
- **Verification:** `check-icon.py` on both SVGs with `--ai`: 0 errors, 0 warnings. `--png status/weather-clear`: all ten sizes ok. Previewed Inkscape exports at 16/22/32/48/128 and the rendered 48/16 PNGs; shadow present, not cut off.
- **Deviations:** none
- **Open issues:** none
