# Create or change a Luna icon: procedure

> Written with AI assistance (Claude Code, Claude Opus 5.5 / claude-opus-5-5); see AI-DISCLOSURE.md.

This is the **step-by-step procedure** for making a new icon, modifying
one, or re-rendering one. Every rule it relies on (sizes, strokes,
colours, shadows, names) is in [icon-generation.md](icon-generation.md),
and each step names the section to follow. When the two seem to differ,
**the guide wins**: this file says only *what to do in which order*.

To remove an icon, follow [remove-icon.md](remove-icon.md) instead.

Do the steps in order. Don't skip a step because it "obviously" passes.
**Stop** points mean: stop and tell the human, don't work around it.

## 0. Before you start

- Note your **tool and exact model** (e.g. `Claude Code / Claude Opus 5.5
  (claude-opus-5-5)`). Every disclosure needs it (guide §11.1). If you
  can't determine the model, you will write `model not recorded` and say
  so in your report.
- Use a scratch directory for previews and test renders, never the theme
  tree.

## 1. Pin down what is being made — guide §3

1. Work out the **icon name** (`<context>/<icon-name>`, the
   Freedesktop/Breeze name apps request) and the **SVG name** (path under
   `icons-svg/`). If the request names a reference icon, such as a Breeze
   SVG, open it.
2. Check it doesn't already exist:
   ```bash
   find home/dot-local/icons/Luna/48x48 -name '<icon-name>.png' -exec ls -l {} \;
   find icons-svg -iname '*<keyword>*'
   ```
   - It exists as a real icon and you were asked for a new one: **stop**
     and ask whether to modify it instead.
   - It exists as an alias (symlink): **stop** and ask. Replacing it
     changes every icon name that shares that target.
3. Find 2–3 **sibling icons** in the same context to match, and any
   existing parts to reuse (folder, sheet of paper, monitor…).

**Modifying or re-rendering** an existing icon: read its entries in
`ai-icon-log.md` (if any), then skip to step 3 (modify) or step 5
(re-render only).

## 2. Concept — guide §4, §5

Decide the metaphor (≤ 3 objects, no letters or faces), straight-on or
angled perspective, and the colour families. Make sure it can read at
16 px. Write the concept down; it goes in the log.

## 3. Draw the SVG master — guide §5, §6.1–6.3

- New master: `icons-svg/<svg-dir>/<name>.svg`, a **48×48** canvas
  (`width="48" height="48" viewBox="0 0 48 48"`).
- Size and position (§6.2): **long side 46 px**, centred on (23, 23),
  nothing crossing the page edge, no leftover artwork beside the canvas.
- Colours from the Luna palette (§5.1–5.2), outlines on every object,
  light from the upper left, **no drop shadow** in the SVG.
- Add the **AI marker** as the first child of `<svg>` (§11.1):
  ```xml
  <!-- AI: created by <tool> (<model>) on YYYY-MM-DD; see instructions/ai-icon-log.md -->
  ```
  When **modifying**, keep the existing markers and add a
  `<!-- AI: modified by … -->` line below them.

## 4. Size variants, only if needed — guide §6.4

Preview the master at 16 px (step 5.2). Make a `<name>.16.svg` (16×16
canvas) **only** if it doesn't read. Then redraw for 16:

- long side 15 px, centred on (7.5, 7.5);
- strokes 0.5–0.75 px preferred, 0.25–1 px allowed, and the
  simple-icon exception declared if you need it.

`.32.svg` / `.24.svg` variants are rare. Note that a `.32.svg` also
renders 24, 22 and 16. Every variant carries the AI marker too.

## 5. Check before rendering — guide §9

1. Static checks on **every** SVG you created or changed:
   ```bash
   python3 instructions/check-icon.py --ai icons-svg/<svg-dir>/<name>.svg [icons-svg/<svg-dir>/<name>.16.svg]
   ```
   Fix every **ERROR** in the SVG and re-run until there are none. Read
   every **warning** and either fix it or justify it in the log
   (Deviations).
2. Preview, then **look at the images** (16, 22, 32, 48, 128):
   ```bash
   for s in 16 22 32 48 128; do
     inkscape -w $s -h $s -o <scratch>/<name>-$s.png icons-svg/<svg-dir>/<name>.svg
   done
   ```
   Use the `.16.svg` for 16 if it exists. Compare at 48 with the sibling
   icons from step 1.3 for size, weight, perspective and saturation. If
   16 doesn't read, go back to step 4.

## 6. Render the PNGs — guide §7

```bash
instructions/render-icon.sh <svg-dir>/<name> <context>/<icon-name>            # navy shadow (default)
instructions/render-icon.sh --black <svg-dir>/<name> <context>/<icon-name>    # if the siblings use black
```

- This runs `krita-shadow.py`, the **only** allowed way to make final
  shadows. It finds Krita or downloads it temporarily, and it cleans up
  Krita's `.png~` backups.
- Render failed, or Krita can't be found or downloaded: **stop** and
  report. Never fake the shadow with another tool, and never leave a
  partial or unshadowed set in the theme.
- Never edit the PNGs. To change anything, fix the SVG and render again.

## 7. Aliases, only if asked or clearly needed — guide §8

Relative symlinks, all ten sizes, never copies.

## 8. Check the result — guide §9

```bash
python3 instructions/check-icon.py --png <context>/<icon-name> [--png <context>/<alias>]
git status --short
```

Open the rendered 48 and 16 PNGs and look at them: the shadow should be
present, nothing cut off, and the icon should match the preview.
`git status` must show only your SVG(s), the PNGs, any symlinks and the
records from step 9.

## 9. Records — guide §11, §11.1

1. Add an entry at the top of `instructions/ai-icon-log.md` using its
   template, with action `new`, `modified` or `re-rendered`. The
   **Agent** field gives tool and exact model. Fill in every field.
   **Verification** has the `check-icon.py` results; **Deviations** has
   every justified warning or exception.
2. Update the **Icons** row in `AI-DISCLOSURE.md` and the "AI usage"
   sentence in `README.md` so they list this icon with tool and model.

## 10. Report — guide §10

Report to the human:

- the concept;
- the files (SVGs, PNGs, aliases);
- the variants and why;
- the shadow;
- the check results;
- how Krita was obtained;
- the log and disclosure updates;
- any deviation.

Don't commit unless asked. A commit ends with the AI trailer naming tool
and model.

If the human doesn't want the icon after all, it's an experiment:
remove it with [remove-icon.md](remove-icon.md). If it was never
committed, it leaves no trace.
