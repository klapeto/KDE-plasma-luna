#!/usr/bin/env python3
"""Render one review sheet for a Luna icon SVG, to look at before rendering PNGs.

Usage (from the repository root):
    python3 instructions/preview-icon.py SVG [--ref REF_SVG] [--sibling PNG ...] [--object ID ...] -o SHEET.png

Example:
    python3 instructions/preview-icon.py icons-svg/places/network-folder.svg \
        --ref /usr/share/icons/breeze/places/48/folder-network.svg \
        --sibling home/dot-local/icons/Luna/48x48/places/folder.png \
        -o /tmp/scratch/network-folder-sheet.png

Written with AI assistance (Claude Code, Claude Opus 5.5 / claude-opus-5-5); see AI-DISCLOSURE.md.

The sheet has three rows, every cell scaled to the same display size:
  1. the icon at 16, 22, 32, 48 and 128 px (small sizes enlarged with hard
     pixels, so you see exactly what the user sees), plus the 128 px icon
     with the XP perspective grid over it (icon-generation.md section 5.3). Size variants are
     picked like krita-shadow.py does: each size uses the smallest
     <name>.<S>.svg with S >= size, otherwise the master.
  2. SILHOUETTES in solid black: the whole icon at 16 and 48 px, then EACH
     OBJECT on its own at 48 px. Objects are the top-level elements of the
     SVG that have an id (e.g. <g id="cloud">), or the ids given with
     --object. Use them for the silhouette test in icon-generation.md
     section 9: overlapping objects merge in the whole-icon silhouette, so
     judge each object's shape from its own cell.
  3. the reference (if --ref) at 16 and 48 px and up to three sibling PNGs.
Previews have no drop shadow; the real shadow comes only from render-icon.sh.
Needs: inkscape, Pillow.
"""
import argparse
import os
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET

from PIL import Image, ImageDraw

CELL = 160          # display size of every cell
PAD = 10
LABEL = 16
BG = (236, 233, 216)  # XP "Luna" window background


def render(svg, size, tmp, obj=None):
    out = os.path.join(tmp, f"{os.path.basename(svg)}-{size}-{obj or 'all'}.png")
    cmd = ["inkscape", "-w", str(size), "-h", str(size), "-o", out]
    if obj:
        cmd += [f"--export-id={obj}", "--export-id-only", "--export-area-page"]
    subprocess.run(cmd + [svg], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    return Image.open(out).convert("RGBA")


def xp_grid(im):
    """Overlay the XP perspective grid (Microsoft Figure 7): vertical lines,
    and horizontals converging on a vanishing point at (239, -3) per 48 px."""
    n = im.width
    out = im.copy()
    layer = Image.new("RGBA", out.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    vx, vy, colour = 239 / 48 * n, -3 / 48 * n, (0, 150, 90, 150)
    for i in range(9):
        x = i * n / 8
        d.line([(x, 0), (x, n)], fill=colour)
    for i in range(1, 9):
        y0 = i * n / 8
        d.line([(0, y0), (n, y0 - (y0 - vy) * n / vx)], fill=colour)
    out.alpha_composite(layer)
    return out


def top_level_ids(svg):
    """ids of the top-level objects; Inkscape layers are looked inside."""
    skip = {"defs", "metadata", "namedview", "title", "desc", "style"}
    layer = "{http://www.inkscape.org/namespaces/inkscape}groupmode"

    def walk(parent):
        ids = []
        for el in parent:
            tag = el.tag.split("}")[-1] if isinstance(el.tag, str) else ""
            if not tag or tag in skip:
                continue
            if tag == "g" and el.get(layer) == "layer":
                ids += walk(el)
            elif el.get("id"):
                ids.append(el.get("id"))
        return ids
    return walk(ET.parse(svg).getroot())


def variant(svg, size):
    base = svg[:-4]
    for s in sorted({16, 22, 24, 32}):
        if s >= size and os.path.exists(f"{base}.{s}.svg"):
            return f"{base}.{s}.svg"
    return svg


def silhouette(im):
    a = im.getchannel("A").point(lambda v: 255 if v >= 128 else 0)
    black = Image.new("RGBA", im.size, (0, 0, 0, 255))
    black.putalpha(a)
    return black


def fit(im):
    method = Image.NEAREST if im.width <= 64 else Image.LANCZOS
    return im.resize((CELL, CELL), method)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("svg")
    ap.add_argument("--ref", help="reference SVG or PNG, e.g. the Breeze icon")
    ap.add_argument("--sibling", action="append", default=[], help="sibling Luna PNG (48 px), up to 3")
    ap.add_argument("--object", action="append", default=[],
                    help="id of an object to show as its own silhouette (default: top-level ids)")
    ap.add_argument("-o", "--out", required=True, help="output PNG (use a scratch directory)")
    a = ap.parse_args()

    for f in [a.svg] + ([a.ref] if a.ref else []) + a.sibling:
        if not os.path.isfile(f):
            sys.exit(f"preview-icon.py: file not found: {f}")
    rows = []
    with tempfile.TemporaryDirectory() as tmp:
        rows.append([(f"{s} px", render(variant(a.svg, s), s, tmp)) for s in (16, 22, 32, 48, 128)])
        rows[0].append(("128 + XP grid", xp_grid(rows[0][-1][1])))
        objs = a.object or top_level_ids(a.svg)
        rows.append([("silhouette 16", silhouette(render(variant(a.svg, 16), 16, tmp))),
                     ("silhouette 48", silhouette(render(a.svg, 48, tmp)))] +
                    [(f"object '{o}' 48"[:24], silhouette(render(a.svg, 48, tmp, o))) for o in objs[:4]])
        if not objs:
            print("note: no top-level ids found; give each object a <g id=...> "
                  "(or use --object) to get per-object silhouettes", file=sys.stderr)
        third = []
        if a.ref:
            for s in (16, 48):
                im = render(a.ref, s, tmp) if a.ref.endswith(".svg") else \
                    Image.open(a.ref).convert("RGBA").resize((s, s), Image.LANCZOS)
                third.append((f"reference {s}", im))
        for p in a.sibling[:3]:
            third.append((os.path.basename(p)[:22], Image.open(p).convert("RGBA")))
        if third:
            rows.append(third)

    cols = max(len(r) for r in rows)
    w = cols * (CELL + PAD) + PAD
    h = len(rows) * (CELL + LABEL + PAD) + PAD
    sheet = Image.new("RGB", (w, h), BG)
    d = ImageDraw.Draw(sheet)
    for r, row in enumerate(rows):
        for c, (label, im) in enumerate(row):
            x = PAD + c * (CELL + PAD)
            y = PAD + r * (CELL + LABEL + PAD)
            im = fit(im)
            sheet.paste(im, (x, y), im)
            d.text((x, y + CELL + 2), label, fill=(0, 0, 0))
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    sheet.save(a.out)
    print(a.out)


if __name__ == "__main__":
    sys.exit(main())
