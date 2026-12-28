# Creating Luna icons: instructions for AI agents

> Written with AI assistance (Claude Code; first version: model not recorded; rewritten and revised with Claude Opus 5.5 / claude-opus-5-5); see AI-DISCLOSURE.md.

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

This guide is the **rulebook**. The step-by-step procedures live in
separate files, and each step names the section of this guide it follows:

- **Create, modify or re-render an icon:** [create-icon.md](create-icon.md)
- **Remove an icon:** [remove-icon.md](remove-icon.md)

In Claude Code these load as the `generate-icon` and
`remove-generated-icon` skills. Other agents open the files directly.

What you must deliver for one icon:

| File | Required |
|---|---|
| `icons-svg/<svg-dir>/<name>.svg`: the master | always |
| `icons-svg/<svg-dir>/<name>.<S>.svg`: simplified variant for size S and below | only when section 6.4 calls for one |
| `home/dot-local/icons/Luna/<S>x<S>/<context>/<icon-name>.png` for S = 512, 256, 128, 96, 64, 48, 32, 24, 22, 16 | all ten, rendered by `krita-shadow.py` (section 7) |
| Relative symlinks for alias names | only if requested or obviously needed |
| An entry in `instructions/ai-icon-log.md` | **always**, for every task that touches an icon (section 11) |

Do **not** edit `index.theme`. All ten sizes × all contexts are already
declared. Edit it only to add a whole new context or size, and then edit
**both** `index.theme` and `index_workaround.theme`.

## 2. Sources

| Source | Use it for |
|---|---|
| This repo: `krita-shadow.py`, `shadow-styles/*.asl`, `icons-svg/`, `home/dot-local/icons/Luna/`, `README.md` ("SVG Icon contribution guide lines") | Pipeline, sizes, content boxes, shadows, layout. **Authoritative.** |
| `external-docs/microsoft-guidelines.md`: Microsoft, *Creating Windows XP Icons* (2001). Figures are in `external-docs/images/`. There is also a PDF copy, but text can't be extracted from it, so use the `.md`. | Visual language: perspective, light, outlines, colour, conceptualisation. |
| `instructions/luna-icons.gpl` | **The palette to import into Inkscape** (5.2): the XP colours plus Luna's neutrals and extras. |
| `instructions/windows-xp-icon-palette.gpl` | Microsoft's 31-colour XP palette exactly as published (Figure 6), for reference. |
| `instructions/check-icon.py` | Automated checks (section 9). |
| `instructions/preview-icon.py` | Review sheet: sizes, silhouettes, reference and siblings in one image (section 9). |
| `instructions/create-icon.md` | **Procedure** for creating, modifying or re-rendering an icon. |
| `instructions/batch-icons.md`, `instructions/batch-icons.py`, `instructions/icon_parts.py` | **Procedure** and scripts for making one batch of `instructions/missing-icons.md`. |
| `instructions/remove-icon.md`, `instructions/remove-icon.sh` | **Procedure** and helper script for removing an icon completely: SVGs, PNGs, aliases, then log and disclosure. |
| `instructions/render-icon.sh`, `instructions/krita_shadow_runner.py` | Headless rendering with `krita-shadow.py` (section 7). |

Ignore the Microsoft guide's production steps: Photoshop, FreeHand, Gif
Movie Gear, 8-bit and 4-bit indexed images, magenta transparency keys,
`.ico` and `.bmp` strips. Luna ships 32-bit RGBA PNGs at ten sizes made
from SVG. Use only the guide's style and concept rules.

## 3. Names, paths and existing icons

Two trees with **different layouts**:

| | SVG sources: `icons-svg/` | Theme PNGs: `home/dot-local/icons/Luna/<S>x<S>/` |
|---|---|---|
| Organised by | Topic. Free-form subfolders are allowed, e.g. `actions/zoom/`, `status/battery/`, `mime/`, `logos/`, `objects/`. Put no loose files directly in `icons-svg/` or `actions/`; use lower case and hyphens, unless the installed icon name is spelled otherwise, and don't reuse the name of another SVG | Freedesktop **context**: `actions applets apps categories devices emblems emotes mimetypes notifications places preferences status` |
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
  logo artwork is `icons-svg/logos/windows.svg` and `icons-svg/logos/windows.16.svg`.
- Design for 16×16 first. If the idea can't read at 16 px, simplify it
  until it can.
- **Translate a reference, don't trace it.** A reference icon (usually
  Breeze) gives you the *subject and composition*, never the style.
  Breeze is flat and minimal; Luna needs volume, highlights and the
  object's characteristic details. If the reference leaves out a detail
  that defines the object in XP style (a sun's rays, a folder's tab),
  add it. A Luna icon that is just the Breeze shapes with gradients is
  wrong.
- **Match the existing Luna version of each object.** Many objects are
  already drawn in this theme (a cloud, a folder, a sheet of paper, a
  monitor). Search for each one, in the SVGs and the rendered theme:
  ```bash
  find icons-svg -iname '*<keyword>*'
  find home/dot-local/icons/Luna/48x48 -iname '*<keyword>*'
  ```
  If one exists, it defines that object's shape and colours: look at it
  and match it (or reuse its parts). Only if none exists, work from the
  Microsoft guide's figures (`external-docs/`) and the real object.
- **Every object keeps its real silhouette.** Before drawing, write down
  each object's defining shape features as **checkable facts**, taken
  from the existing Luna version (or, failing that, the real object):
  counts, proportions, which edges are straight or curved, and its
  colours. For example: "2 rounded bumps on top, the larger one on the
  left; rounded bottom; about 1.6× wider than tall; white to light grey".
  Straight edges are allowed only where the real object has them. Never
  flatten or cut a side to fit the canvas, to sit on the canvas edge, or
  to meet another object: make the object smaller or move it instead.
- **One group per object.** Put each object in its own top-level group
  with an `id` naming it, e.g. `<g id="sun">…</g><g id="cloud">…</g>`.
  The review sheet (section 9) then shows each object's silhouette on its
  own, which is the only way to judge overlapping objects.
- **Look-alikes are a failure.** If an object could be mistaken for
  something else (a box, folder, blob, bean, egg, speech bubble, coin,
  plate or button), change the shape until it can't. Fixing one problem
  must not create another: a box made "rounder" easily becomes a blob, so
  re-check every fact you wrote down after each fix.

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
5. **Perspective** (Microsoft Figure 7; details and numbers in 5.3):
   - Default for objects with depth (folders, boxes, devices, buildings):
     the **XP perspective**. The object is turned so its right side
     recedes, and seen slightly from above. Vertical edges stay vertical;
     horizontal edges rise towards the right and converge on a vanishing
     point far to the right, just above the top of the icon.
   - **Straight-on** for documents and paper, symbol icons (warning,
     information, `+`/`−`), and single flat or round objects such as a
     magnifying glass, a disc or a clock face.
   - Secondary objects overlap the main object, usually in front of it at
     the lower right. They are angled (often rotated, like the picture in
     Figure 7) or straight-on, whichever reads better (Figure 9: the CD,
     photo and clock are straight-on in front of angled main objects).
   - At 16 px an angle that doesn't read may be dropped for straight-on.
6. **Use rich, saturated colour.** This is "fun, color, and energy", not
   flat, grey or corporate. Everyday devices should look modern and
   consumer-like.
7. **Don't put a drop shadow in the SVG.** It is added to the PNGs (section 7).
   That is the shadow of the whole icon. Shadows *inside* the icon are rule 8.
   **Leave the PNG shadow out at every size for simple lines and plain letters
   without a background, and for solid objects at the sizes where it makes the
   icon blurry** (section 7.3).
8. **Give an object that lies on another one an internal shadow.** This
   means an object in a window, on a page or on a tile, and a badge on top
   of another object. It lifts the upper object off the surface.
   - **Look:** the object's silhouette in black, moved down and to the side,
     directly behind the object. There are two styles; the surface decides:
     - **Soft light on a file page** (`mime/` icons): a sharp silhouette with `mix-blend-mode:soft-light`,
       which turns the page a crisp darker blue. This is the maintainer's
       style, see `mime/theme-file` and `mime/key-file`. Use it for every
       object in such an icon, also where it covers a picture on the page.
     - **Black and blurred on everything else:** windows, tiles, boxes,
       badges on other objects. The generated `actions/` icons with a page
       use it too, so match their siblings. Soft light is invisible on white and leaves
       dark stains on saturated colours, so never use it on Luna's window.

     | Style | Canvas | Offset x / y | Blur (`stdDeviation`) | Opacity |
     |---|---|---|---|---|
     | Soft light | 48 | +1.5 / +1.5 | none | 100% |
     | Soft light | 16 | +0.5 / +0.5 | none | 100% |
     | Blurred | 48 | +1 / +0.75 | 0.7 | 50% |
     | Blurred | 16 | +0.5 / +0.4 | 0.25 | 50% |

   - **Right or left?** Normally the shadow falls to the lower right. If the
     object sticks out on the **right** of the object below, that side has no
     surface to catch the shadow, so it hardly shows. Drop it to the lower
     **left** instead: same values, negative x. Example: the cube in
     `mime/virtualbox-hdd`. An object that sticks out on both sides, or only
     on the left, keeps the shadow on the right.
   - **Clip it to the surface below.** It must never fall outside the icon's
     artwork, where the PNG shadow takes over.
   - **One shadow per object**, not per shape. Flat content gets none: text,
     lines, menu rows, bars that are part of the window.
   - **At 16 px, leave it out** when several small objects sit close
     together. It only makes them muddy.
   - **Match the family.** If the maintainer's own icons of the same family
     have no such shadow (batteries, `folder-music`, signal bars), leave it
     out of the generated siblings too, or ask.
   - **How:** `cast_shadow()` in `icon_parts.py`, with the object's group,
     and `soft_light=True` or `left=True` where the points above ask for it.
     By hand in Inkscape: duplicate, fill black, move, blur, clip. Never use
     an `feOffset` filter (6.1).

   The generated icons made before this rule were checked on 2026-12-26 and
   follow it, including the left shadow. Those without one have flat content
   or belong to a family without it (security shields, network computers,
   `document-encrypted` and its siblings, and those named above).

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

### 5.2 Inkscape palette (`luna-icons.gpl`)

[`instructions/luna-icons.gpl`](luna-icons.gpl) holds 48 colours, laid
out as 11 columns:

- the 31 XP colours, one family per row, dark → light;
- 9 **neutrals** from black to white;
- 8 **Luna extras**: the shadow navy `#0D1A33`; the most-used non-XP
  colours in `icons-svg/`, namely `#333399`, `#2DA8FF`, `#74C0FF`,
  `#CCFFFF` and `#00BF00`; and the maintainer's two strong blues:
  - **info blue `#0072F9`**: discs, tiles, letters and arrows that need a
    bright, saturated blue (info and question discs, Bluetooth);
  - **jacket blue `#5465FD`**: clothes and other blue-violet surfaces
    (the person's jacket, the album cover, the iris of the eye).

Every swatch is named with its family and hex code. `check-icon.py`
accepts all of its colours without a warning.

To use it in Inkscape, install it once:

```bash
mkdir -p ~/.config/inkscape/palettes
cp instructions/luna-icons.gpl ~/.config/inkscape/palettes/
```

Restart Inkscape, then pick **Luna Icons** in the palette menu (the ☰ at
the right end of the bottom palette bar, or **Object → Swatches**). GIMP
and Krita can import the same file.

### 5.3 The perspective grid (Microsoft Figure 7)

Figure 7 (`external-docs/images/ms997636.winxpicons7(en-us,msdn.10)_Cbig.gif`)
shows a folder on the grid. The numbers below were measured from that
figure: each grid line was traced and fitted, and the figure's icon area
(the grey square, 153 px) was mapped onto the 48×48 canvas. The existing
Luna icons (`places/folder`, `devices/computer`, `devices/printer`)
match it.

**Grid lines in Figure 7**, from top to bottom (canvas y where each line
meets the left edge of the icon area, and its angle):

| Grid line | y at left edge | Rises to the right by |
|---|---|---|
| 1 | 4.8 | 2.0° |
| 2 | 16.8 | 4.9° |
| 3 | 28.6 | 7.6° |
| 4 | 40.6 | 10.5° |

So the angle grows by about **2.8° for every 12 px lower** in the icon.
The vertical grid lines are exactly vertical (0°), evenly spaced
(about 5.8 canvas px apart); the horizontal lines are about 12.5 px apart
at the left edge and closer together at the right.

What that means for drawing:

- **Verticals stay vertical** and parallel. Don't tilt vertical edges.
- **Horizontals converge on one vanishing point** to the right. On the
  48×48 canvas it is at about **(239, −3)**: five canvas widths to the
  right, just above the top edge. A horizontal edge's angle depends on
  its height, from about 1° at the top of the icon to 12° at the bottom:

  | Edge at y | 0 | 10 | 23 | 36 | 46 |
  |---|---|---|---|---|---|
  | Angle (left half of the icon) | 1° | 3° | 6° | 9.5° | 12° |
  | Angle (right half) | 1° | 4° | 8° | 11.5° | 14° |

  Never draw all horizontal edges at one angle: the bottom edge of a face
  is always steeper than its top edge.
- **Faces get shorter to the right.** A front face 36 px wide has its
  right edge about **85%** as tall as its left edge (about 80% across the
  whole 46 px content width).
- **Seen slightly from above.** The eye level is just above the top of
  the icon, so a little of the top surface of boxes and devices is
  visible (printer, hard disk), and nothing of the bottom.

To place a point on a receding horizontal edge, move it towards the
vanishing point: an edge that starts at (x₀, y₀) ends at x₁ with

```
y₁ = y₀ − (y₀ + 3) · (x₁ − x₀) / (239 − x₀)
```

e.g. a folder front from x = 4 to 40 with left edge y = 14 … 42 has its
right edge at y ≈ 11.4 … 35.1. On other canvases scale the vanishing
point with the canvas (16×16: about (80, −1); 256×256: about (1275, −16)).

The review sheet (section 9) overlays this grid on the 128 px preview,
so you can check that edges follow it.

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

### 6.2 Size and position

**Content box.** The shadow falls to the **lower right** (135°), so the
artwork lives in a box that leaves a strip free on the right and bottom:

| Canvas | Content box | Long side of the artwork (**required**) | Centre of the artwork |
|---|---|---|---|
| 16 | 0..15 | **15 px** | (7.5, 7.5), ±0.75 |
| 32 variant | 0..30 | **30 px** | (15, 15), ±1 |
| 48 (master) | 0..46 | **46 px** | (23, 23), ±1.5 |
| 24 variant | 0..22 | 22 px | (11, 11) |
| 256 (old masters) | 0..246 | 246 px | (123, 123) |

The 16, 32 and 48 values are the maintainer's explicit sizes. The 24
and 256 rows apply the same rule (long side = content box). The README
gives the 16 px content box as 14×14, but 15 is the size to use.

**Rules:**

1. **The long side must fill the content box: at least 15 px at 16,
   30 px at 32, and 46 px at 48.** Width *or* height, whichever is larger, reaches
   the full box, whatever the shape. Don't shrink an object to "leave
   air" around it: the content box already includes the shadow margin.
   This is measured on the visual bounding box, so strokes count.
   **Small variations are accepted:** up to **0.5 px at 16 and 32**, and
   **1 px at 48** (e.g. a 45 px long side at 48, or artwork reaching
   46.5). For other canvases, one 48-grid pixel applies (5.3 px at 256).
   Aim for the exact size. The tolerance absorbs rounding and anti-aliasing;
   it is not a smaller target.
2. **Centre it in the content box**, both horizontally and vertically, at
   (23, 23) on a 48 canvas or (7.5, 7.5) on a 16 canvas. Don't centre it
   on the canvas (24, 24) and don't push it into a corner. With a 46 px
   long side, the artwork then spans exactly 0..46 along that axis.
3. **Keep the natural proportions of the object.** Only the long side is
   fixed. Size the short side by shape (typical values from the existing
   icons):

   | Shape | Examples | 48 px (w × h) | 16 px (w × h) |
   |---|---|---|---|
   | Square-ish | folders, devices, emblems, globes | 46 × 43–46 | 15 × 14–15 |
   | Tall | documents, files, books, phones, calculators | **35–37** × 46 | **11–12** × 15 |
   | Wide | windows, consoles, address books, certificates | 46 × **31–38** | 15 × **10–12** |

4. **Composite icons** (main object plus a secondary object or emblem):
   the **combined** bounding box follows rules 1–3. Shrink the main object
   just enough to make room for the overlapping secondary object (section
   5, perspective), and look at a similar existing composite icon for its
   proportions.
5. **Use the same size for the same object.** When a concept recurs (a
   folder, a sheet of paper, a monitor), copy the proportions from an
   existing icon instead of re-deciding them.

With the accepted variation, about 70% of the existing 48 masters and
86% of the 16px variants meet the size rule. The rest are noticeably
smaller. Don't copy their size. The rule applies to every SVG you create
or modify.

**Nothing may be clipped by the page.** Inkscape exports only the page
(the viewBox), and anything outside it is cut off silently.

- No visible part of the artwork may cross the page edge. Within the
  content box this can't happen. Watch out for strokes, glows and
  highlights that stick out, and for objects nudged past the edge.
- Don't leave spare or reference artwork parked beside the canvas. It
  isn't exported, it makes the file harder to work with, and it gets
  copied along into new icons. Delete it before saving. Keep references
  in a separate file instead.
- Don't use the page edge as a crop. If a shape must be cut, cut the path
  itself (Path → Intersection or Difference) or use a clip path inside the
  content box.

`check-icon.py` measures what Inkscape actually renders (invisible and
clipped-away content is ignored):

- **error:** artwork crosses the page edge and is cut off;
- **warning:** leftover artwork lies entirely outside the page.

`check-icon.py` reports an **error** only when the artwork leaves the
content box, or its long side falls short, by more than the accepted
variation. It
**warns** when the centre is more than 1.5 px (0.75 px at 16) from the
content-box centre. A composite icon can be slightly off-centre on
purpose, so judge that warning by eye.

**Exception: overlay badges.** Small badges drawn to sit in one corner of
another icon (e.g. `actions/code/static.svg`) are exempt from rules 1
and 2. Copy the size and position of an existing badge of the same kind,
and declare it as the first child of `<svg>`:
`<!-- luna: size-exception: overlay badge, bottom-left -->`.
Record it under **Deviations** in the log entry. With the marker, the
size and centre errors become warnings.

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
- **Stroke width on a 16×16 canvas: prefer 0.5–0.75 px.** This is the
  width as rendered, after any group or path `transform`. Use 0.5–0.75 px
  for outlines and detail lines alike.
  - **Allowed range is 0.25–1 px.** Go outside the preferred band only
    when a specific line needs it: 1 px where an outline would otherwise
    get lost, 0.25 px for the finest hairline accent. Anything thicker
    clogs the icon, and anything thinner disappears.
  - `check-icon.py` reports an ERROR for any visible stroke outside
    0.25–1 px, and a warning listing strokes outside 0.5–0.75 px. Widths are measured at the rendered 16 px size, so the few old
  `.16.svg` files drawn on a 256 canvas are judged correctly.
  The rule applies to every 16px SVG you create or modify.

  **Exception: very simple icons.** A 16px icon that is a single bold
  glyph (an arrow, a play/pause/skip button, a plus or minus sign, a check
  mark) may use strokes thicker than 1 px, up to **2.5 px**, when a thicker
  stroke is what makes the glyph read. Examples are the ~2 px strokes in
  `actions/navigation/go-*.16.svg` and `actions/player/*.16.svg`. To use
  the exception:
  - The icon must be very simple: one object and **at most 8 drawn
    shapes**. `check-icon.py` counts them.
  - Declare it in the SVG, with a reason, as the first child of `<svg>`:
    `<!-- luna: stroke-exception: single arrow glyph -->`
  - Record it under **Deviations** in the `ai-icon-log.md` entry.
  - The 0.25 px minimum still applies. Inner detail lines stay within
    0.25–1 px wherever the glyph allows it.

  With a valid declaration, `check-icon.py` reports a warning instead of
  an error. A missing reason, more than 8 shapes, or strokes above 2.5 px
  remain errors.
- Snap to the pixel grid (whole-pixel edges). With a 1 px stroke, put the
  path on half-pixel coordinates so the line covers exactly one pixel.
- **Keep the symbol of a file page inside the page's border.** At 16 px a
  page is 12 px wide, border included. The symbol on it stays **1.5–2 px**
  away from the page's outer edge on the left, right and bottom, so it is
  **8–9 px wide**. Don't enlarge it over the border to keep it readable:
  simplify it (`GO` or `P` drawn on whole pixels, fewer details). This is
  about the symbol itself: its internal shadow may fall onto the border. Only signs
  in a corner, letter tiles and the band of a template go over the edge. A
  page may start at 0 or at 1.5 px, so measure from the page, not the canvas.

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
- `--no-shadow-at SIZES` leaves the shadow out at small sizes where it
  would blur the icon (7.3).
- `--no-shadow` leaves it out at every size: for icons that are only simple
  lines or plain letters (7.3), or when a human asks for it.
- Objects marked `class="no-shadow"` in the SVG get no shadow, the others do (7.3).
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

Never leave a partial PNG set in the theme tree, nor unshadowed PNGs of
an icon that needs a shadow.

### 7.3 Leave the shadow out for simple lines, and where it makes the icon blurry

The shadow lifts solid objects off the background. Under a thin line or a
letter it only makes the stroke look heavier and smears its edge, at large
sizes too. At small sizes it can also blur solid icons: it is about 2 px wide
at every size from 16 to 48 (7.1), so it fills gaps that are no wider. Hence
two rules:

**A. Simple lines and plain letters without a background: no shadow at any
size**, from 16 to 512 px. This is decided **per shape**, not per icon:

- **No shadow:** thin lines, curves, dashes and line arrows (`draw-arrow`),
  rows of text lines, small nodes and bullets on or beside lines, corner marks,
  and plain letters, digits and signs in one flat colour
  (`format-text-subscript`).
- **Shadow as usual:** every solid object in the same icon, such as the pen of
  `draw-path`, a glossy arrow, a badge, a filled box, scissors or a pointer.
- **Doesn't count as a line:** lines and letters **on** a background (a page,
  window, tile, disc), where the background casts the shadow; a line that is a
  detail of a solid object, such as a cable, sound waves or speed lines; glossy
  letters with an outline.

How:

- **Only lines or letters:** `render-icon.sh --no-shadow`, or in a batch
  `batch-icons.py render … --flat <icon>=all`.
- **Lines and solid objects:** add `class="no-shadow"` to the line objects (a
  group or a single shape) in the SVG, e.g. `<g id="lines" class="no-shadow">`,
  and render as usual. `render-icon.sh` sees the marks and lets
  `krita-shadow.py` render lines and solid objects separately. Usually rule B
  applies too (`text-wrap`: `--no-shadow-at 16,22,24,32`). If a size with a
  shadow is drawn from a `.16.svg`, mark that file as well; the script stops if
  you forget.
- Icons of one family are treated alike. Write "none (7.3 A)" or "lines without
  shadow (7.3 A)" in the log's PNGs field.

**B. Everything else: leave the shadow out only at the sizes where it blurs the
icon, and keep it at all others.** The rest of this section is about this rule.

- **Which icons:** judge by the picture, not by the subject. Typical cases:
  - many small parts close together, or narrow gaps that carry the meaning
    (`drag-surface`, `distribute-graph`, `fingerprint`)
  - solid objects next to lines or letters (`text-wrap`, `format-add-node`)

  Icons that are mainly one solid object (a box, disc, page, window, cloud)
  usually keep the shadow at every size.
- **Treat a family alike.** Icons that appear side by side, such as the
  `distribute-*` tools, use the same sizes. If the siblings are the
  maintainer's own, match them or ask.
- **Which sizes:** those where the thinnest important line or gap is about
  2 px or less. For solid objects next to lines or letters these are mostly
  **16, 22, 24 and 32**. From 48 px up the shadow stays.
  Sturdier icons, such as glossy arrows or small boxes close together, need
  it only at **16, 22 and 24**, or only at 16.
- **Check:** look at the rendered 16, 22, 24 and 32 PNGs. If in doubt,
  render both versions into a scratch directory (`--out`) and compare them.
  The version whose shape is easier to recognise wins.
- **First improve the drawing.** If the icon is unclear at 16 px even
  without the shadow, it needs a simpler `.16.svg` (6.4).
- **How:** `render-icon.sh --no-shadow-at 16,22,24,32`, or in a batch
  `batch-icons.py render … --flat <icon>` (these four sizes) or
  `--flat <icon>=16,22`. The SVG keeps its normal content box (6.2).
- Note the sizes in the log's PNGs field, e.g. "navy, none at 16–32 (7.3)".

Rule A was added on 2026-12-27, and 194 AI-made icons were re-rendered for it.
The maintainer's own icons were left as they are, except `draw-path`.

Icons made before this rule (2026-12-25) may still be blurry at small
sizes. The AI-made ones were checked at 16 px on 2026-12-26 and 177 were corrected.
Correct others when you change them for another reason, or when asked.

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

**2. Look at it.** Make the review sheet in the scratchpad and **view
the image**:

```bash
python3 instructions/preview-icon.py icons-svg/<svg-dir>/<name>.svg \
  --ref <reference.svg> --sibling home/dot-local/icons/Luna/48x48/<context>/<sibling>.png \
  -o <scratch>/<name>-review.png
```

It shows the icon at 16, 22, 32, 48 and 128 px (small sizes enlarged
with hard pixels), the 128 px icon over the XP perspective grid
(section 5.3), black **silhouettes** of the whole icon at 16 and
48 px and of **each object on its own** (the top-level groups with an
`id`, section 4), the reference and up to three siblings, all in one
image. If it prints "no top-level ids found", group the objects and make
the sheet again.

Answer each question below from what you **see in the sheet**, not from
what you meant to draw. **Be strict: when unsure, the answer is no.** A
"no" means redraw and make a new sheet:

1. **Silhouette test.** In each object's own silhouette, check every
   shape fact you wrote down for the concept (section 4), **one by one,
   and count**: how many bumps or rays do
   you see, is the bottom flat or bulging, about how many times wider
   than tall is it? Any point not met is a "no".
2. **Look-alike test.** Cover the colour cells and look only at each
   object's silhouette: name what it looks like. If the first thing it
   resembles is not the object (box, folder, blob, bean, egg, speech
   bubble, button, coin), it's a "no".
3. **16 px test.** In the 16 px cell, are the objects still separate and
   recognisable, with visible outlines and nothing mushy? Does each one
   still show its main feature (e.g. rays, bumps, a folded corner)?
4. **Colour test.** Do each object's fill and outline match the colours
   you wrote down, and the existing Luna version of the object if there
   is one?
5. **Style test.** Next to the siblings, do size, weight, perspective,
   saturation and light from the top left match? In the "128 + XP grid"
   cell, do the angled objects' horizontal edges follow the grid lines
   and their verticals stay vertical (section 5.3)? Next to the reference,
   is it a translation into Luna style, not a copy of the flat shapes?

Record the answers in the log's **Verification** field, one short line
per question, with the counts and what each object reads as (e.g.
"cloud silhouette: 2 top bumps, rounded bottom, ~1.6:1; reads as a
cloud").
"Reads fine", "legible" or "Yes" on its own is not an answer.

**3. After rendering the PNGs:**

```bash
python3 instructions/check-icon.py --png <context>/<icon-name> [--png <context>/<alias>]
git status --short   # only the intended SVGs, PNGs and symlinks; no raster/ folder
```

This checks that all ten exist and are S×S RGBA with transparent
corners and anti-aliased alpha. Open the 48 and 16 PNGs and confirm
the shadow is present (or absent as 7.3 says) and not cut off at the right or bottom edge. If it
is cut off, shrink the SVG artwork and render again.

If any check fails, fix the **SVG** and render again. Never retouch PNGs.

## 10. Report

Include:

- the concept and why you chose it
- the SVG path(s), and the icon name and context
- the alias links
- which size variants you created and why
- the shadow variant, and the sizes without it (7.3)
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
- The log is **append-only**, with one exception: when an icon whose files
  were never committed is removed, its entries are removed as well (see
  [remove-icon.md](remove-icon.md)). Otherwise never edit or remove
  earlier entries. To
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

  `<model>` is the **exact model**: its product name and, where
  available, its ID, e.g.
  `Claude Code (Claude Opus 5.5 / claude-opus-5-5)` or
  `LM Studio (qwen2.5-coder-32b-instruct Q4_K_M)`. "Local model", "AI" or
  a tool name on its own is not enough. In LM Studio, look it up with
  `lms ps --json` (or `~/.lmstudio/bin/lms ps --json`); see
  create-icon.md step 0. If you truly can't determine your model, write `model not recorded` and say so in your report, so the
  human can fill it in.

  On an existing SVG, keep any earlier markers and add a new line below
  them.
- **Check it:** run `python3 instructions/check-icon.py --ai <svg>…`. It
  fails if the marker is missing or doesn't name a specific model.
- **Commit trailer.** If asked to commit, end the message with a
  trailer naming the tool and model, e.g.
  `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>` or
  `Assisted-by: <tool> (<model>)`.
- **Non-icon files.** AI-written scripts or docs get a
  `Written with AI assistance (<tool>, <model>); see AI-DISCLOSURE.md`
  line near the top and a row (tool and model) in `AI-DISCLOSURE.md`.
- **The log entry's Agent field** names the tool and the exact model in
  the same way.

