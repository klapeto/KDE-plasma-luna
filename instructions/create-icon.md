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
  (claude-opus-5-5)`). Every disclosure needs it (guide §11.1).
  - **LM Studio (e.g. Bionic):** run `lms ps --json`, or
    `~/.lmstudio/bin/lms ps --json` if `lms` isn't found. Record the
    loaded LLM's `displayName`, `modelKey` and `quantization.name`, e.g.
    `LM Studio Bionic (Muse Glimmer 1.5 / meta/muse-glimmer-1.5, Q4_K)`.
    Don't put extra parentheses inside the marker's model text.
  - Only if you still can't determine the model, write `model not
    recorded` and say so in your report.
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

Decide the metaphor (≤ 3 objects, no letters or faces), the colour
families, and the **perspective of each object** (guide §5 item 5):
the angled XP perspective for objects with depth, straight-on for
documents, symbols and flat or round single objects. Make sure it can read at
16 px. Then, for **each object**:

- search for an **existing Luna version** (`find icons-svg -iname
  '*<keyword>*'`, guide §4). If there is one, open it: it defines the
  object's shape and colours;
- write down its **defining shape features** as checkable facts with
  counts and proportions, taken from that version (or the real object if
  there is none), e.g. "2 rounded bumps on top, the larger one on the
  left; rounded bottom; about 1.6× wider than tall";
- write down its **colours** (from that version, and guide §5.1);
- what in the **reference** you keep (subject, composition) and what you
  change to make it Luna style (volume, highlights, missing details).
  Don't copy the reference's flat shapes.

Write the concept down; it goes in the log.

## 3. Draw the SVG master — guide §4, §5, §5.3, §6.1–6.3

- New master: `icons-svg/<svg-dir>/<name>.svg`, a **48×48** canvas
  (`width="48" height="48" viewBox="0 0 48 48"`).
- Size and position (§6.2): **long side 46 px**, centred on (23, 23),
  nothing crossing the page edge, no leftover artwork beside the canvas.
- **Angled objects follow the XP grid** (§5.3): verticals stay
  vertical, horizontal edges rise to the right towards the vanishing
  point at (239, −3) (steeper lower down), and faces get shorter to the
  right. Use the formula in §5.3 to place the right-hand corners.
- **Each object in its own top-level group with an `id`** naming it
  (`<g id="sun">`, `<g id="cloud">`), so the review sheet can show each
  object's silhouette (§4).
- Colours from the Luna palette (§5.1–5.2) and the colours you wrote
  down in step 2, outlines on every object,
  light from the upper left, **no drop shadow** in the SVG, but an internal shadow under an
  object that lies on another one (section 5, rule 8).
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
2. Make the review sheet, then **look at the image** (guide §9.2):
   ```bash
   python3 instructions/preview-icon.py icons-svg/<svg-dir>/<name>.svg \
     --ref <reference.svg> --sibling home/dot-local/icons/Luna/48x48/<context>/<sibling>.png \
     -o <scratch>/<name>-review.png
   ```
   It shows 16–128 px, the 128 px icon over the XP perspective grid,
   black silhouettes of the whole icon and of each object, the reference and the siblings from step 1.3. Answer the five
   questions in guide §9.2 (silhouette, look-alike, 16 px, colour, style)
   from what you see. Check each object's own silhouette against the
   shape facts you wrote down in step 2, **counting** bumps, rays and
   proportions. Be strict: when unsure, the answer is no. After a fix,
   re-check every point, not only the one you fixed.
   - Any "no": fix the SVG (step 3, or step 4 for 16 px) and make a new
     sheet. Don't go on to rendering.
   - Keep the answers; they go in the log's Verification field.

## 6. Render the PNGs — guide §7

```bash
instructions/render-icon.sh <svg-dir>/<name> <context>/<icon-name>            # navy shadow (default)
instructions/render-icon.sh --black <svg-dir>/<name> <context>/<icon-name>    # if the siblings use black
instructions/render-icon.sh --no-shadow-at 16,22,24,32 <svg-dir>/<name> <context>/<icon-name>  # if the shadow blurs it there
instructions/render-icon.sh --no-shadow <svg-dir>/<name> <context>/<icon-name>  # only simple lines or plain letters
```

- **Simple lines and plain letters without a background:** no shadow at any size
  (guide §7.3 A). If the icon also has solid objects, mark the lines with
  `class="no-shadow"` in the SVG and render without `--no-shadow`.
- **Small sizes of other icons:** solid parts beside lines, and narrow gaps, turn blurry under the
  shadow. Leave it out at the sizes where that happens, and only there. Guide §7.3
  says how to decide.
- This runs `krita-shadow.py`, the **only** allowed way to make final
  shadows. It finds Krita or downloads it temporarily, and it cleans up
  Krita's `.png~` backups.
- Render failed, or Krita can't be found or downloaded: **stop** and
  report. Never fake the shadow with another tool, and never leave a
  partial set in the theme, or an unshadowed one that needs a shadow.
- Never edit the PNGs. To change anything, fix the SVG and render again.

## 7. Aliases, only if asked or clearly needed — guide §8

Relative symlinks, all ten sizes, never copies.

## 8. Check the result — guide §9

```bash
python3 instructions/check-icon.py --png <context>/<icon-name> [--png <context>/<alias>]
git status --short
```

Open the rendered 48 and 16 PNGs and look at them: the shadow should be
present (absent for lines and letters, and at the sizes you chose, under §7.3), nothing cut off, and the icon should match the preview.
`git status` must show only your SVG(s), the PNGs, any symlinks and the
records from step 9.

## 9. Records — guide §11, §11.1

1. Add an entry at the top of `instructions/ai-icon-log.md` using its
   template, with action `new`, `modified` or `re-rendered`. The
   **Agent** field gives tool and exact model. Fill in every field.
   **Verification** has the `check-icon.py` results and your answers to
   the five review-sheet questions (with counts, and what each object
   reads as in its silhouette and at 16 px); **Deviations** has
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
