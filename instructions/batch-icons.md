# Make one batch of missing icons: procedure

> Written with AI assistance (Claude Code, Claude Opus 5.6 / claude-opus-5-6); see AI-DISCLOSURE.md.

For one batch of [missing-icons.md](missing-icons.md), e.g. "do D03". It is
[create-icon.md](create-icon.md) for many icons at once: the same rules apply,
from [icon-generation.md](icon-generation.md) (the rulebook), which you read
first. Do **one batch per session**, and never two at the same time: parallel
Krita or Inkscape runs fail, and Krita then shows error dialogs on the desktop.

`B` below is `python3 instructions/batch-icons.py` (its docstring lists every
option), and `<scratch>` a temporary directory outside the repository.

1. **Look.** `B show D03`, then `B refs D03 -o <scratch>/refs.png` and view it.
   Find Luna objects to reuse with `B parts folder arrow clock -o <scratch>/parts.png`.
   See also what the earlier batches did in [ai-icon-log.md](ai-icon-log.md)
   (D01 folders, D02 mail), so that the same idea gets the same object.
2. **Concept.** For each icon, choose at most 3 objects. Prefer existing Luna
   artwork, and use one consistent badge per meaning across the batch. Check
   that each alias suits the picture. If Luna already has a fitting icon,
   link to it instead of drawing.
3. **Draw.** Write a throwaway script `<scratch>/build.py` with
   [icon_parts.py](icon_parts.py), writing to `<scratch>/svg/<svg-dir>/`:

   ```python
   import sys; sys.dont_write_bytecode = True  # no __pycache__ in the repository
   sys.path.insert(0, '<repo>/instructions')
   from icon_parts import *
   out = Output('<scratch>/svg', agent='<tool> (<model> / <model id>)')

   # ready-made layouts: a master's path is enough, the .16 one is found by itself
   out.folder('places/folder-build', 'apps/services')
   out.envelope('actions/mail/mail-queue', 'objects/clock')

   # your own drawing, on a 100x100 canvas, used like a master
   define('down', lg('a', (0, '#ccffcc'), (.35, '#66cc33'), (1, '#009900'), x2=.6),
          path('M30 4 H70 V48 H96 L50 97 L4 48 H30 z', 'url(#a)', '#006600', 4.5))

   # any other composition: 48 px content box 0..46, 16 px content box 0..15
   out.icon('actions/x/document-later',
            [part('mime/document', (0, 0, 36, 46), 'document', align=(0, 0)),
             part('objects/clock', (20, 20, 26, 26), 'clock', align=(1, 1))],
            [part('mime/document.16', (0, 0, 11, 15), 'document', align=(0, 0), strokes=STROKES_16),
             part('objects/clock.16', (6, 6, 9, 9), 'clock', align=(1, 1), strokes=STROKES_16)])
   ```

   `part()` also takes `rot`, `flip`, `drop` and `colours`; `silver()` and
   `recolour()` make variants. Always make a 16 px version of a composite icon.
   The masters' built-in drop shadows were removed; if a copy still brings one,
   leave it out with `drop`, and tell the user which master has it.
   An object that lies on another one gets an internal shadow (guide 5, rule 8):
   put `cast_shadow(obj, 48, clip)` (or `16`) in the list right before the object.
4. **Check.** `B check <scratch>/svg` until there are no errors, then
   `B sheet <scratch>/svg -o <scratch>/sheet.png` and view it. For every newly
   drawn or recoloured object, also make the review sheet of one icon with
   `preview-icon.py` and answer the five questions (create-icon.md step 5).
5. **Install and render.** Copy the SVGs to `icons-svg/` with `cp -n` (first make
   sure that none exists there). Then `B render D03 --svg-dir actions/x`, with
   `--map <icon>=<svg>` where the names differ. For the shadow (guide 7.3), add
   `--flat <icon>=all` for icons that are only simple lines or plain letters (none at
   any size), and `--flat <icon>` for others that it makes blurry at small sizes
   (none at 16, 22, 24 and 32 px). Mark lines beside solid objects with
   `class="no-shadow"` in the SVG. It takes about 4 s per icon:
   run it in the background, and run nothing else with Inkscape meanwhile.
6. **Link.** `B link D03 -n`, read it, then `B link D03`. Use
   `--to <name>=<target>` where another icon fits better than Breeze's choice.
   Keep the "For the log" line.
7. **Verify.** `B verify D03 -o <scratch>/final.png` and view the sheet.
8. **Record.** One log entry for the batch, the icon lists in
   `AI-DISCLOSURE.md` and `README.md` (including "Pending manual review"),
   and `B done D03`. `git status --short` must show nothing else.
9. **Report** the concept, what needs the maintainer's eye (weak at 16 px,
   deviations, changed links) and the check results. Don't commit unless asked.

**Alias batches (A01-A09)** need only steps 1, 2, 6, 7, 8 and 9. For lines marked
**[choose]**, compare the candidates with `B parts` or in the theme and set
the better one with `--to`.
