# Creating Luna icons: instructions for AI agents

> Written with AI assistance (Claude Code); see AI-DISCLOSURE.md.

Follow these steps to add or change an icon in this theme, a Windows XP
"Luna" style icon set for KDE Plasma. Every rule here was checked against
the repository's files (scripts, `.asl` shadow styles, `index.theme`, and
the existing SVGs and PNGs). Where the repository and the prose
`README.md` disagree, the repository files win. This document records
those cases.

**Never guess sizes, shadow values, paths or names.** If something here
doesn't fit the task, stop and ask the human.

---

## 1. Quick start

```text
1. Check the icon doesn't already exist     (section 3)
2. Pick the concept and composition         (section 4)
3. Draw the SVG master on a 48×48 canvas    (sections 5, 6)
4. Draw size variants only if needed        (section 6.4)
5. Self-check: run check-icon.py, preview   (section 9)
6. Render 10 shadowed PNGs: render-icon.sh (section 7; downloads Krita if needed)
7. Add alias symlinks if needed             (section 8)
8. Check again with --png, then report      (sections 9, 10)
9. Log the change in ai-icon-log.md         (section 11, required)
```

What you must deliver for one icon:

| File | Required |
|---|---|
| `icons-svg/<svg-dir>/<name>.svg`: the master | always |
| `icons-svg/<svg-dir>/<name>.<S>.svg`: simplified variant for size S and below | only when section 6.4 calls for one |
| `home/dot-local/icons/Luna/<S>x<S>/<context>/<icon-name>.png` for S = 512, 256, 128, 96, 64, 48, 32, 24, 22, 16 | all ten, rendered by `krita-shadow.py` (section 7) |
| Relative symlinks for alias names | only if requested or obviously needed |
| An entry in `instructions/ai-icon-log.md` | **always**, for every task that touches an icon (section 11) |

Do **not** edit `index.theme`. All ten sizes × ten contexts are already
declared. Edit it only to add a whole new context or size, and then edit
**both** `index.theme` and `index_workaround.theme`.

## 2. Sources

| Source | Use it for |
|---|---|
| This repo: `krita-shadow.py`, `shadow-styles/*.asl`, `icons-svg/`, `home/dot-local/icons/Luna/`, `README.md` ("SVG Icon contribution guide lines") | Pipeline, sizes, content boxes, shadows, layout. **Authoritative.** |
| `external-docs/microsoft-guidelines.md`: Microsoft, *Creating Windows XP Icons* (2001). Figures are in `external-docs/images/`. There is also a PDF copy, but text can't be extracted from it, so use the `.md`. | Visual language: perspective, light, outlines, colour, conceptualisation. |
| `instructions/windows-xp-icon-palette.gpl` | The 31-colour XP palette (Figure 6), importable into Inkscape and GIMP. |
| `instructions/check-icon.py` | Automated checks (section 9). |
| `instructions/render-icon.sh`, `instructions/krita_shadow_runner.py` | Headless rendering with `krita-shadow.py` (section 7). |

Ignore the Microsoft guide's production steps: Photoshop, FreeHand, Gif
Movie Gear, 8-bit and 4-bit indexed images, magenta transparency keys,
`.ico` and `.bmp` strips. Luna ships 32-bit RGBA PNGs at ten sizes made
from SVG. Use only the guide's style and concept rules.

## 3. Names, paths and existing icons

Two trees with **different layouts**:

| | SVG sources: `icons-svg/` | Theme PNGs: `home/dot-local/icons/Luna/<S>x<S>/` |
|---|---|---|
| Organised by | Topic. Free-form subfolders are allowed, e.g. `actions/zoom/`, `status/battery/`, `mime/`, `logos/`, `network/` | Freedesktop **context**: `actions apps categories devices emblems mimetypes notifications places preferences status` |
| File name | Descriptive (`font-file-ttf.svg`) | The exact Freedesktop or Breeze **icon name** that apps request (`application-x-font-ttf.png`) |

`krita-shadow.py` maps one to the other with two variables:
`svgFileName` (relative to `icons-svg/`, without `.svg`) and `outFileName`
(`<context>/<icon-name>`, without `.png`).

Before drawing anything:

```bash
# Is the requested name already present (as a file or an alias)?
find home/dot-local/icons/Luna/48x48 -name '<icon-name>.png' -exec ls -l {} \;
# Is there an SVG for the same concept you should edit or reuse instead?
find icons-svg -iname '*<keyword>*'
```

- If the name exists as a symlink, the icon is an alias. Changing it means
  changing its target (or re-pointing the link), not adding a file.
- If a similar concept already exists, reuse its parts (folder body, sheet
  of paper, monitor, emblems) so that the set stays consistent. Copy the
  shapes from the existing SVG rather than redrawing them.
- Icon names are lower-case kebab-case and follow the Freedesktop or
  Breeze names. Look at a Breeze theme
  (`/usr/share/icons/breeze/`) if you're unsure which name an app requests.

## 4. Concept (Microsoft "Step 1")

- Use an established, instantly recognisable metaphor. Consistency with
  sibling icons matters more than novelty.
- **Use three objects at most.** Typically a main object plus one or two
  overlapping secondary objects or an emblem.
- **No letters, words, hands or faces.** Show people generically.
  Language-neutral marks such as `+`, `−`, `✓`, `×` and arrows are fine.
- Never use the Windows flag except in a Windows Update icon. The existing
  logo artwork is `icons-svg/windows-logo.svg` and `icons-svg/apps/windows.16.svg`.
- Design for 16×16 first. If the idea can't read at 16 px, simplify it
  until it can.

## 5. Luna style (Microsoft "Icon Design Overview", as practised here)

1. **Light comes from the upper left**, with ambient fill elsewhere.
   Highlights go top-left and the darkest tones bottom-right.
2. **Use gradients for volume.** Almost every shape is a linear or radial
   gradient, not a flat fill.
3. **Soft, slightly rounded corners and edges**, never razor-sharp boxes.
4. **Outlines on every object** provide definition on any background. Use a
   darker shade of the object's own hue (navy on blue, dark red on red,
   dark green on green, dark brown on gold) or `#000000`/`#0d1a33` for
   neutral objects. Never outline with a mid or pale tone.
5. **Perspective:**
   - Default: the XP perspective grid, with objects seen slightly from
     above and turned (see `external-docs/images/…winxpicons7…gif`).
   - **Straight-on** for documents and paper, symbol icons (warning,
     information, `+`/`−`), and single objects such as a magnifying glass.
   - Secondary objects overlap the main object, normally at an angle, but
     straight-on when that reads better.
6. **Use rich, saturated colour.** This is "fun, color, and energy", not
   flat, grey or corporate. Everyday devices should look modern and
   consumer-like.
7. **Don't put a drop shadow in the SVG.** It is added to the PNGs (section 7).
   A small internal shadow, where one object sits on another, is allowed:
   - general rule: offset +0.75/+0.75, 23% blur
   - on the 48 master: +1 x / +0.75 y, 20% blur, 83% opacity

   Use it sparingly, never on every shape.

### 5.1 Colour

The palette is Microsoft Figure 6, 31 colours (also in
`windows-xp-icon-palette.gpl`). Use it as the **anchor for every hue**:

| Family | Dark → light |
|---|---|
| Warm | `#990000` `#996600` `#CC9900` `#FF3300` `#FF794B` `#FF9933` `#FFCC00` `#FFCC66` `#FFDB9D` `#FFFF00` `#FFFF99` |
| Blue | `#333366` `#003399` `#0066CC` `#0083D7` `#0099FF` `#3E9ADE` `#99CCFF` `#B4E2FF` `#DEFFFF` |
| Violet / pink | `#666699` `#6666CC` `#9999CC` `#9999FF` `#CCCCFF` `#FFCCFF` |
| Green | `#006600` `#009900` `#66CC33` `#99FF66` `#CCFFCC` |

Rules, calibrated to the existing set:

- Main fills and gradient endpoints come from the palette. Intermediate
  gradient stops between two swatches of the same family are fine. Don't
  introduce hues the chart doesn't have.
- **White `#FFFFFF` and neutral greys are allowed.** They are the most-used
  colours in the existing set, for paper, metal, plastic and specular
  highlights. Keep greys slightly cool to sit next to the blues.
- Limit each icon to one or two families plus neutrals, e.g. blue with a
  warm accent, or green with yellow.
- Never use magenta `#FF00FF`. It is a legacy transparency key.

## 6. Drawing the SVG

### 6.1 Canvas

- New masters are **48×48**: `width="48" height="48" viewBox="0 0 48 48"`.
  This is what nearly all recent icons use. About a third of the older
  masters are 256×256. When editing one of those, keep its canvas.
- `width`/`height` **must equal** the viewBox size, square, with no units
  other than px. A few old files say `width="3840"`. Don't copy them,
  because Inkscape would export them mis-scaled.
- Inkscape SVG is fine (the namespaces and `sodipodi:namedview` are
  harmless). Keep paths editable.
- Forbidden: embedded `<image>` rasters, `<text>` (convert to paths, and
  avoid letters anyway), and drop-shadow filters (`feOffset`).

### 6.2 Content box: leave room for the shadow

The shadow falls to the **lower right** (135°). Anchor artwork at the
**top-left** (0, 0) and keep it inside the content box. The remaining
right and bottom strip belongs to the shadow.

| Canvas | Content box | Notes |
|---|---|---|
| 48 (master) | 0..46 | Typical icons span about 44–46 in their larger dimension. |
| 256 (old masters) | 0..246 | |
| 16 variant | 0..14 | 15 is the hard limit, and many existing 16 px icons use it. |
| 24 variant | 0..22 | Not in the README. Derived from the 48 shadow it shares. |
| 32 variant | 0..30 | |

Fill the box. An icon that uses less than about 60% of it looks small
next to its siblings (tall objects like documents can be narrower).

### 6.3 Pixel alignment

At 48 px, one SVG unit is one pixel. Put horizontal and vertical edges and
1-unit strokes on whole or half coordinates so they render crisp. Outline
width is about 1 unit at 48 (`stroke-width` ≈ 1). Thinner strokes vanish
when the master is scaled down to 22–32 px.

### 6.4 Size variants (`<name>.<S>.svg`)

`krita-shadow.py` renders sizes **largest first**. For each size it uses
`<name>.<S>.svg` if that file exists. Otherwise it **keeps using the last
file it used**. So:

- a `.32.svg` also renders 24, 22 and 16, unless a `.16.svg` exists
- a `.16.svg` alone affects only 16

Create a variant only when the downscaled master loses recognition: thin
strokes, small details, a secondary object turning to mush. Render a
preview and look at it (section 9) before deciding. In the repo,
`.16.svg` is common (about 300), `.32` and `.24` are rare.

A variant has `width`, `height` and viewBox equal to its size. Redraw it
**for** that size. Don't just rescale it:

- Drop secondary objects or details first. Keep the silhouette.
- Use fewer gradient stops and colours: keep the darkest and brightest
  values, drop the tints.
- Use bolder strokes. A 1 px outline is 1 unit on a 16 canvas.
- Snap to the pixel grid (whole-pixel edges).

## 7. Rendering the PNGs

### 7.1 Shadow styles (verified from `shadow-styles/*.asl`)

All styles use Multiply blend, a 135° angle and choke 0.
`shadow.<S>.asl` = **black `#000000`**. `shadow-alt.<S>.asl` = **navy
`#0d1a33`** (RGB 13, 26, 51).

| Size | Distance | Size (blur) | Opacity | Style file |
|---|---|---|---|---|
| 16, 22, 24, 32, 48 | 2 | 2 | 90% | `*.48.asl`. The small sizes are symlinks to it. |
| 64 | 2 | 3 | 90% | `*.64.asl` |
| 96 | 3 | 4 | **80%** | `*.96.asl` |
| 128 | 3 | 4 | 90% | `*.128.asl` |
| 256 | 5 | 8 | 90% | `*.256.asl` |
| 512 | 12 | 16 | 90% | `*.512.asl` |

- Use one variant for all ten sizes of an icon. Look at the sibling icons
  in the same context and match whatever they use.
  `krita-shadow.py`'s default is `altShadow = True` (navy).
- Microsoft's original was distance 2, size 2, black at 75%. Luna
  deliberately uses the values above. Don't "correct" them.

### 7.2 Render with `krita-shadow.py` (the only way to make final shadows)

`krita-shadow.py` at the repo root is the **only** supported way to produce
the final PNGs. For each size it exports the SVG with Inkscape, opens the
result in Krita, applies the `.asl` layer style to the `Background` layer
and saves it. Never approximate the shadow with ImageMagick, Pillow, SVG
filters or anything else. It won't match the rest of the set.

The script is written for Krita's Scripter (it calls `Krita.instance()`,
and its paths are hard-coded), so **don't edit it**. Run it through
`instructions/render-icon.sh`, which runs it unchanged and headlessly via
Krita's `kritarunner`. The script's top-level settings are filled in by
`instructions/krita_shadow_runner.py`.

```bash
# preview into a scratch directory first
instructions/render-icon.sh --out <scratch>/render <svg-dir>/<name> <context>/<icon-name>
# final: write into home/dot-local/icons/Luna/<S>x<S>/<context>/
instructions/render-icon.sh <svg-dir>/<name> <context>/<icon-name>
```

- `<svg-dir>/<name>` is the master's path under `icons-svg/`, without
  `.svg`. Size variants (`.<S>.svg`) are picked up automatically (6.4).
- The shadow is navy (`shadow-alt`) by default. Pass `--black` for
  `shadow.<S>.asl` (7.1).
- `--no-shadow` exists only for when a human asks for it.
- Needs `inkscape` on PATH. It must be the system Inkscape, not Krita's.

**Finding Krita.** The script looks for Krita in this order:

1. `$KRITA_APPIMAGE`
2. `kritarunner` on PATH
3. a `krita-*-x86_64.AppImage` within two levels of `$HOME`
4. otherwise it **downloads Krita temporarily**: a pinned AppImage of
   about 365 MB from `download.kde.org`, saved to a temp directory and
   deleted on exit.

Set `KRITA_NO_DOWNLOAD=1` to forbid the download. If the download is
impossible (no network), stop and tell the human. Never fall back to
another shadow method.

The script checks that all ten PNGs were rewritten and prints Krita's
Python traceback on failure. It has been verified against the committed
`actions/zoom-original` PNGs and matches them to within 3/255 per pixel.

A human can still run `krita-shadow.py` by hand in the Krita GUI
(**Tools → Scripts → Scripter**) after editing its variables. Agents
use `render-icon.sh`.

`convert-to-ico.sh FILE SUB` only exports **unshadowed** PNGs (despite
its name it makes no `.ico`), and it creates a stray `raster/` folder.
Don't use it.

Never leave a partial PNG set or unshadowed PNGs in the theme tree.

## 8. Aliases

One drawing often serves several icon names. The theme uses **relative
symlinks**, one per size (around 800 per size directory), for example
`48x48/devices/video-display.png -> monitor.png`, and across contexts
`../status/network-bluetooth.png`.

```bash
for s in 512 256 128 96 64 48 32 24 22 16; do
  ln -s <target>.png home/dot-local/icons/Luna/${s}x${s}/<context>/<alias>.png
  # across contexts: ln -s ../<other-context>/<target>.png …
done
```

- Create all ten links, and keep them relative (never absolute paths).
- Never copy the PNG to make an alias.

## 9. Verify (required)

**1. Static checks** on every SVG you created or changed. This needs
`inkscape`, plus Pillow for `--png`:

```bash
python3 instructions/check-icon.py icons-svg/<svg-dir>/<name>.svg [icons-svg/<svg-dir>/<name>.16.svg]
```

It checks the canvas (`width`/`height` match the viewBox), the artwork
bounding box against the content box, forbidden `<image>`, `<text>` and
`feOffset`, magenta, and colours off the palette. Fix every ERROR.
Read the warnings: colours off the palette are fine as gradient
in-betweens, but not as new hues.

**2. Look at it.** Render previews into the scratchpad and **view the
images**. Check 16, 22, 32 and 48 at minimum:

```bash
for s in 16 22 32 48 128; do
  inkscape -w $s -h $s -o <scratch>/<name>-$s.png icons-svg/<svg-dir>/<name>.svg   # use the .16.svg for 16 if present
done
```

Check that at 16 px the concept is still recognisable, outlines are
visible, nothing is blurry or mushy, and light comes from the top left.
Compare it with 2–3 sibling icons from the same context at 48 px. Do
size, weight, perspective and colour saturation match?

**3. After rendering the PNGs:**

```bash
python3 instructions/check-icon.py --png <context>/<icon-name> [--png <context>/<alias>]
git status --short   # only the intended SVGs, PNGs and symlinks; no raster/ folder
```

This checks that all ten exist and are S×S RGBA with transparent
corners and anti-aliased alpha. Open the 48 and 16 PNGs and confirm
the shadow is present and not cut off at the right or bottom edge. If it
is cut off, shrink the SVG artwork and render again.

If any check fails, fix the **SVG** and render again. Never retouch PNGs.

## 10. Report

Include:

- the concept and why you chose it
- the SVG path(s), and the icon name and context
- the alias links
- which size variants you created and why
- the shadow variant
- the `check-icon.py` output summary
- how Krita was obtained (found or temporarily downloaded)
- every file created or changed
- the `ai-icon-log.md` entry and the disclosure markers added (section 11)
- any deviation from this document, stated explicitly

## 11. Log the change in `ai-icon-log.md`

**Required.** Every AI task that creates, modifies, re-renders, aliases,
renames or deletes an icon (SVG, PNG or symlink) must add an entry to
[`instructions/ai-icon-log.md`](ai-icon-log.md). This includes small
fixes and tasks that end with PNGs still to be rendered.

- Write **one entry per task**, at the top of "Entries" (newest first),
  using the template in that file. A task that touches several icons lists
  them all in one entry.
- Fill in every field. Write "none" for empty ones, and don't drop fields.
- The entry is part of the change. Include it in the same change (and
  commit, if asked to commit) as the icon files.
- The log is **append-only**. Never edit or remove earlier entries. To
  correct an earlier entry, add a new one that refers to it.
- The task is not finished, and you must not report it as done, until the
  entry exists. Mention the entry in your report (section 10).

### 11.1 Disclose in the files and commits too

The log is one of several disclosures. All of them are required (see
[`AI-DISCLOSURE.md`](../AI-DISCLOSURE.md)):

- **SVG marker.** Every SVG you create or edit carries this XML comment as
  the first child of the root `<svg>` element. Inkscape keeps comments
  when it saves.

  ```xml
  <!-- AI: created|modified by <tool> (<model>) on YYYY-MM-DD; see instructions/ai-icon-log.md -->
  ```

  On an existing SVG, keep any earlier markers and add a new line below
  them.
- **Check it:** run `python3 instructions/check-icon.py --ai <svg>…`. It
  fails if the marker is missing.
- **Commit trailer.** If asked to commit, end the message with a
  trailer naming the tool and model, e.g.
  `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>` or
  `Assisted-by: <tool> (<model>)`.
- **Non-icon files.** AI-written scripts or docs get a
  `Written with AI assistance (<tool>); see AI-DISCLOSURE.md` line near
  the top and a row in `AI-DISCLOSURE.md`.

