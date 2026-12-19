#!/usr/bin/env python3
"""Verify Luna icon sources and rendered PNGs against instructions/icon-generation.md.

Usage (from the repository root):
    python3 instructions/check-icon.py SVG [SVG ...] [--png CONTEXT/NAME]

Examples:
    python3 instructions/check-icon.py icons-svg/actions/zoom/zoom-in.svg
    python3 instructions/check-icon.py icons-svg/places/folder-music.svg \
        icons-svg/places/folder-music.16.svg --png places/folder-music

Written with AI assistance (Claude Code); see AI-DISCLOSURE.md.

Exit status: 0 = no errors (warnings may still be printed), 1 = errors found.
Needs: python3, Pillow (only for --png), inkscape (for the bounding-box check).
"""
import argparse
import os
import re
import shutil
import subprocess
import sys
import xml.etree.ElementTree as ET

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PNG_ROOT = os.path.join(ROOT, "home/dot-local/icons/Luna")
PALETTE_FILE = os.path.join(ROOT, "instructions/windows-xp-icon-palette.gpl")
SIZES = [512, 256, 128, 96, 64, 48, 32, 24, 22, 16]
# Content box per canvas size (README). 24 is not in the README: derived from
# the 48 shadow style it shares (2 px distance + 2 px blur). Artwork is
# anchored top-left; the right/bottom margin holds the 135 deg drop shadow.
CONTENT = {16: 14, 22: 21, 24: 22, 32: 30, 48: 46, 64: 61, 96: 93,
           128: 122, 256: 246, 512: 496}
SVG_NS = "{http://www.w3.org/2000/svg}"
# Neutrals that the existing set uses freely (paper, metal, highlights, outlines).
NEUTRAL_OK = {"#ffffff", "#000000", "#0d1a33"}

errors = 0
warnings = 0


def err(msg):
    global errors
    errors += 1
    print(f"  ERROR  {msg}")


def warn(msg):
    global warnings
    warnings += 1
    print(f"  warn   {msg}")


def ok(msg):
    print(f"  ok     {msg}")


def num(value):
    return float(re.sub(r"[a-z%]+$", "", value.strip())) if value else None


def load_palette():
    pal = set()
    with open(PALETTE_FILE) as fh:
        for line in fh:
            parts = line.split()
            if len(parts) >= 3 and all(p.isdigit() for p in parts[:3]):
                pal.add("#%02x%02x%02x" % tuple(int(p) for p in parts[:3]))
    return pal


def is_grey(hex_colour):
    r, g, b = (int(hex_colour[i:i + 2], 16) for i in (1, 3, 5))
    return max(r, g, b) - min(r, g, b) <= 8


def check_svg(path, palette, require_ai=False):
    print(f"\n{os.path.relpath(path, ROOT)}")
    try:
        root = ET.parse(path).getroot()
    except ET.ParseError as e:
        err(f"not valid XML: {e}")
        return

    if require_ai:
        raw = open(path, encoding="utf-8", errors="ignore").read()
        if re.search(r"<!--\s*AI:\s*(created|modified)\b.*?ai-icon-log\.md", raw, re.S):
            ok("AI disclosure marker present")
        else:
            err("missing AI disclosure marker comment (icon-generation.md section 11.1)")

    # 1. Square canvas, width/height equal to the viewBox (else Inkscape
    #    exports a stretched or mis-scaled PNG).
    vb = root.get("viewBox")
    w, h = num(root.get("width")), num(root.get("height"))
    if not vb:
        err("missing viewBox")
        return
    vx, vy, vw, vh = (float(v) for v in vb.replace(",", " ").split())
    if (vx, vy) != (0, 0) or vw != vh:
        err(f"viewBox must be '0 0 S S', got '{vb}'")
    if w is None or h is None:
        warn(f"no width/height attributes; set width=\"{vw:g}\" height=\"{vh:g}\"")
    elif w != vw or h != vh:
        err(f"width/height ({root.get('width')}x{root.get('height')}) must equal viewBox size ({vw:g})")
    size = int(vw)
    m = re.search(r"\.(\d+)\.svg$", path)
    if m and int(m.group(1)) != size:
        err(f"file is a .{m.group(1)}.svg variant but its canvas is {size}x{size}")
    elif not m and size not in (48, 256):
        warn(f"master canvas is {size}x{size}; new masters should be 48x48 (256x256 also exists in the repo)")
    elif w == vw and h == vh:
        ok(f"canvas {size}x{size}")

    # 2. Forbidden content.
    if root.find(f".//{SVG_NS}image") is not None:
        err("embedded <image> (raster) found; draw it as vector paths")
    if root.find(f".//{SVG_NS}text") is not None:
        err("<text> found; icons carry no letters/words (and fonts would not render reliably)")
    if root.find(f".//{SVG_NS}filter") is not None:
        filters = root.findall(f".//{SVG_NS}filter")
        drop = [f for f in filters if f.find(f"{SVG_NS}feOffset") is not None]
        if drop:
            err("SVG contains an feOffset filter (drop shadow?); drop shadows are added at the PNG stage only")

    # 3. Colours.
    text = open(path, encoding="utf-8", errors="ignore").read()
    used = {c.lower() for c in re.findall(r"(?:fill|stroke|stop-color|flood-color)\s*[:=]\s*\"?\s*(#[0-9a-fA-F]{6})\b", text)}
    if "#ff00ff" in used:
        err("magenta #ff00ff found (legacy transparency key, never used in Luna)")
    off = sorted(c for c in used if c not in palette and c not in NEUTRAL_OK and not is_grey(c))
    if off:
        warn(f"{len(off)} colour(s) outside the XP palette (fine for gradient in-betweens, check hue): {' '.join(off[:12])}{' ...' if len(off) > 12 else ''}")
    else:
        ok(f"{len(used)} colours, all palette or neutral")

    # 4. Artwork stays inside the content box (top-left anchored; the
    #    right/bottom margin is reserved for the 135 deg drop shadow).
    if not shutil.which("inkscape"):
        warn("inkscape not found; skipped bounding-box check")
        return
    res = subprocess.run(["inkscape", "--query-all", path], capture_output=True, text=True)
    first = res.stdout.splitlines()[0] if res.stdout else ""
    try:
        _, bx, by, bw, bh = first.split(",")
        bx, by, bw, bh = (float(v) for v in (bx, by, bw, bh))
    except ValueError:
        warn("could not query drawing bounding box")
        return
    scale = (w / vw) if w else 1.0
    bx, by, bw, bh = (v / scale for v in (bx, by, bw, bh))
    box = CONTENT.get(size, size * 46 / 48)
    # Hard limit: 16px art may reach 15 px (common in the existing set);
    # elsewhere allow half a pixel at 48 of anti-aliasing slack.
    hard = 15 if size == 16 else box + size / 48 * 0.5
    tol = size / 48 * 0.5
    right, bottom = bx + bw, by + bh
    where = f"artwork bbox x={bx:.1f}..{right:.1f} y={by:.1f}..{bottom:.1f}"
    if bx < -tol or by < -tol or right > hard + 0.05 or bottom > hard + 0.05:
        err(f"{where} exceeds content box 0..{box:g} (hard limit {hard:g})")
    elif right > box + 0.05 or bottom > box + 0.05:
        warn(f"{where} uses the {box:g}..{hard:g} slack; aim for 0..{box:g}")
    else:
        ok(f"{where} within 0..{box:g}")
    if bw < box * 0.6 and bh < box * 0.6:
        warn("artwork fills less than 60% of the content box; it will look small next to sibling icons")


def check_pngs(icon):
    try:
        from PIL import Image
    except ImportError:
        err("Pillow not installed; cannot check PNGs")
        return
    print(f"\nPNGs for {icon}")
    for s in SIZES:
        rel = f"{s}x{s}/{icon}.png"
        p = os.path.join(PNG_ROOT, rel)
        if not os.path.exists(p):
            err(f"{rel} missing")
            continue
        im = Image.open(p)
        notes = []
        if im.size != (s, s):
            err(f"{rel} is {im.size[0]}x{im.size[1]}")
            continue
        if im.mode != "RGBA":
            err(f"{rel} mode {im.mode}, expected RGBA")
            continue
        a = im.getchannel("A")
        if min(a.getpixel(c) for c in [(0, 0), (s - 1, 0), (0, s - 1), (s - 1, s - 1)]) == 255:
            err(f"{rel} has opaque corners (baked background?)")
            continue
        alpha_vals = set(a.getdata())
        if alpha_vals <= {0, 255}:
            notes.append("alpha is 1-bit only (no anti-aliasing / no shadow?)")
        if notes:
            warn(f"{rel}: " + "; ".join(notes))
        else:
            ok(rel + (" -> " + os.readlink(p) if os.path.islink(p) else ""))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("svg", nargs="*", help="SVG master and/or size variants")
    ap.add_argument("--ai", action="store_true",
                    help="require the AI disclosure marker comment in each SVG (section 11.1)")
    ap.add_argument("--png", metavar="CONTEXT/NAME", action="append", default=[],
                    help="check the ten rendered PNGs, e.g. places/folder-music")
    args = ap.parse_args()
    if not args.svg and not args.png:
        ap.error("give at least one SVG or --png")
    palette = load_palette()
    for s in args.svg:
        check_svg(os.path.abspath(s), palette, args.ai)
    for icon in args.png:
        check_pngs(icon)
    print(f"\n{errors} error(s), {warnings} warning(s)")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
