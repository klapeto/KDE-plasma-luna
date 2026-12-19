#!/usr/bin/env python3
"""Verify Luna icon sources and rendered PNGs against instructions/icon-generation.md.

Usage (from the repository root):
    python3 instructions/check-icon.py SVG [SVG ...] [--png CONTEXT/NAME]

Examples:
    python3 instructions/check-icon.py icons-svg/actions/zoom/zoom-in.svg
    python3 instructions/check-icon.py icons-svg/places/folder-music.svg \
        icons-svg/places/folder-music.16.svg --png places/folder-music

Written with AI assistance (Claude Code, Claude Opus 5.5 / claude-opus-5-5); see AI-DISCLOSURE.md.

Exit status: 0 = no errors (warnings may still be printed), 1 = errors found.
Needs: python3, Pillow (only for --png), inkscape (for the bounding-box check).
"""
import argparse
import os
import re
import shutil
import subprocess
import tempfile
import sys
import math
import xml.etree.ElementTree as ET

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PNG_ROOT = os.path.join(ROOT, "home/dot-local/icons/Luna")
PALETTE_FILES = [os.path.join(ROOT, "instructions/windows-xp-icon-palette.gpl"),
                 os.path.join(ROOT, "instructions/luna-icons.gpl")]
SIZES = [512, 256, 128, 96, 64, 48, 32, 24, 22, 16]
# Content box per canvas size (README; 16 uses 15 as measured in practice,
# 24 is derived from the 48 shadow style it shares). Artwork is centred in
# the box; the right/bottom margin holds the 135 deg drop shadow.
CONTENT = {16: 15, 22: 21, 24: 22, 32: 30, 48: 46, 64: 61, 96: 93,
           128: 122, 256: 246, 512: 496}
SVG_NS = "{http://www.w3.org/2000/svg}"
# Stroke width rule for 16x16 canvases (rendered px, after transforms).
STROKE_16 = (0.25, 1.0)            # allowed
STROKE_16_PREFERRED = (0.5, 0.75)  # preferred
# Exception for very simple 16px icons (single glyph-like symbol such as an
# arrow or player button), declared with a marker comment in the SVG:
#   <!-- luna: stroke-exception: <reason> -->
STROKE_16_EXCEPTION_MAX = 2.5
SIMPLE_MAX_SHAPES = 8
# Accepted small variation of the artwork size / box edges, in canvas px.
SIZE_TOLERANCE = {16: 0.5, 32: 0.5, 48: 1.0}
# AI marker model names that don't identify a model.
GENERIC_MODELS = {"local model", "model", "ai", "llm", "unknown", "local", "local llm", "assistant"}
SHAPES = {"path", "rect", "circle", "ellipse", "line", "polyline", "polygon"}
NOT_RENDERED = {"defs", "clipPath", "mask", "marker", "symbol", "pattern", "metadata"}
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
    for palette_file in PALETTE_FILES:
        with open(palette_file) as fh:
            for line in fh:
                parts = line.split()
                if len(parts) >= 3 and all(p.isdigit() for p in parts[:3]):
                    pal.add("#%02x%02x%02x" % tuple(int(p) for p in parts[:3]))
    return pal


def is_grey(hex_colour):
    r, g, b = (int(hex_colour[i:i + 2], 16) for i in (1, 3, 5))
    return max(r, g, b) - min(r, g, b) <= 8


def _style(el):
    d = {}
    for part in (el.get("style") or "").split(";"):
        if ":" in part:
            k, v = part.split(":", 1)
            d[k.strip()] = v.strip()
    for k in ("stroke", "stroke-width", "stroke-opacity", "opacity", "display", "vector-effect", "visibility"):
        if el.get(k) is not None and k not in d:
            d[k] = el.get(k).strip()
    return d


def _matrix(transform):
    """2x2 linear part of an SVG transform list (translation is irrelevant)."""
    m = (1.0, 0.0, 0.0, 1.0)
    for name, args in re.findall(r"(matrix|scale|rotate|skewX|skewY|translate)\s*\(([^)]*)\)", transform or ""):
        v = [float(x) for x in re.split(r"[\s,]+", args.strip()) if x]
        if name == "matrix":
            t = (v[0], v[1], v[2], v[3])
        elif name == "scale":
            t = (v[0], 0.0, 0.0, v[1] if len(v) > 1 else v[0])
        elif name == "rotate":
            a = math.radians(v[0]); t = (math.cos(a), math.sin(a), -math.sin(a), math.cos(a))
        elif name == "skewX":
            t = (1.0, 0.0, math.tan(math.radians(v[0])), 1.0)
        elif name == "skewY":
            t = (1.0, math.tan(math.radians(v[0])), 0.0, 1.0)
        else:
            continue
        a, b, c, d = m
        e, f, g, h = t
        m = (a * e + c * f, b * e + d * f, a * g + c * h, b * g + d * h)
    return m


def stroke_widths(root):
    """Yield (element id, rendered stroke width) for every visible stroked shape."""
    def walk(el, inherited, m):
        tag = el.tag.replace(SVG_NS, "")
        if tag in NOT_RENDERED:
            return
        st = dict(inherited)
        own = _style(el)
        if own.get("display") == "none" or own.get("visibility") == "hidden":
            return
        try:
            if float(own.get("opacity", "1")) == 0:
                return
        except ValueError:
            pass
        st.update({k: v for k, v in own.items() if k in ("stroke", "stroke-width", "stroke-opacity", "vector-effect")})
        m2 = m
        if el.get("transform"):
            a, b, c, d = m
            e, f, g, h = _matrix(el.get("transform"))
            m2 = (a * e + c * f, b * e + d * f, a * g + c * h, b * g + d * h)
        if tag in SHAPES:
            stroke = st.get("stroke", "none")
            try:
                visible = stroke not in ("none", "transparent", "") and float(st.get("stroke-opacity", "1")) > 0
                width = float(re.sub(r"(px)?$", "", st.get("stroke-width", "1")))
            except ValueError:
                visible = False
            if visible and width > 0:
                scale = 1.0 if st.get("vector-effect") == "non-scaling-stroke" else math.sqrt(abs(m2[0] * m2[3] - m2[1] * m2[2]))
                yield el.get("id") or tag, width * scale
        for child in el:
            yield from walk(child, st, m2)
    yield from walk(root, {}, (1.0, 0.0, 0.0, 1.0))


def rendered_bounds(path, size, scale):
    """Measure what Inkscape actually renders, not the geometric outline.

    Exports the whole drawing (also anything outside the page) and returns
    a dict in canvas units, or None if it can't be measured:
      on_page: (x0, y0, x1, y1) of visible pixels inside the page, or None
      cut:     visible pixels touching the outside of a page edge (clipped)
      parked:  visible pixels elsewhere outside the page (never exported)
    Invisible content (transparent objects, clipped-away parts, filter
    regions) doesn't count, so it can't cause false errors.
    """
    try:
        from PIL import Image
    except ImportError:
        return None
    q = subprocess.run(["inkscape", "--query-all", path], capture_output=True, text=True)
    try:
        _, bx, by, bw, bh = (q.stdout.splitlines()[0]).split(",")
        bx, by, bw, bh = (float(v) / scale for v in (bx, by, bw, bh))
    except (IndexError, ValueError):
        return None
    if bw <= 0 or bh <= 0:
        return None
    ppu = min(384 / size, 4000 / max(bw, bh))   # rendered pixels per canvas unit
    with tempfile.TemporaryDirectory() as tmp:
        out = os.path.join(tmp, "draw.png")
        subprocess.run(["inkscape", "--export-area-drawing", f"--export-dpi={96 * ppu / scale}",
                        "--export-background-opacity=0", "-o", out, path], capture_output=True)
        if not os.path.exists(out):
            return None
        alpha = Image.open(out).convert("RGBA").getchannel("A")
    W, H = alpha.size
    mask = alpha.point(lambda a: 255 if a >= 32 else 0)  # visible = at least 1/8 opaque
    ux, uy = bw / W, bh / H                               # canvas units per pixel

    def to_px(x, y):
        return (max(0, min(W, round((x - bx) / ux))), max(0, min(H, round((y - by) / uy))))

    def count(box_px):
        x0, y0, x1, y1 = box_px
        if x1 <= x0 or y1 <= y0:
            return 0
        return mask.crop(box_px).histogram()[255]

    # Anti-aliased edge pixels a hair outside the page don't count as cut:
    # allow a quarter of a 48-grid pixel (at least one rendered pixel).
    eps = max(0.25 * size / 48, ux, uy)
    band = eps + 2 * max(ux, uy)                           # then two rendered pixels
    page = (*to_px(0, 0), *to_px(size, size))
    inner = (*to_px(-eps, -eps), *to_px(size + eps, size + eps))
    near = (*to_px(-band, -band), *to_px(size + band, size + band))
    total, on, on_inner, on_near = mask.histogram()[255], count(page), count(inner), count(near)
    on_page = None
    bb = mask.crop(page).getbbox() if on else None
    if bb:
        ox, oy = page[0], page[1]
        on_page = (bx + (ox + bb[0]) * ux, by + (oy + bb[1]) * uy,
                   bx + (ox + bb[2]) * ux, by + (oy + bb[3]) * uy)
    return {"on_page": on_page, "cut": on_near - on_inner, "parked": total - on_near, "total": total}


def count_shapes(root):
    """Number of drawn shape elements (outside defs, clip paths, masks, ...)."""
    def walk(el):
        tag = el.tag.replace(SVG_NS, "")
        if tag in NOT_RENDERED or "display:none" in (el.get("style") or "").replace(" ", ""):
            return 0
        return (tag in SHAPES) + sum(walk(c) for c in el)
    return walk(root)


def check_svg(path, palette, require_ai=False):
    print(f"\n{os.path.relpath(path, ROOT)}")
    try:
        root = ET.parse(path).getroot()
    except ET.ParseError as e:
        err(f"not valid XML: {e}")
        return

    if require_ai:
        raw = open(path, encoding="utf-8", errors="ignore").read()
        markers = re.findall(r"<!--\s*AI:\s*(created|modified)\s+by\s+(.+?)\s+on\s+\d{4}-\d{2}-\d{2}.*?ai-icon-log\.md\s*-->", raw, re.S)
        if not markers:
            err("missing AI disclosure marker comment, or not in the documented format (icon-generation.md section 11.1)")
        for _, who in markers:
            m_model = re.search(r"\(([^()]+)\)\s*$", who)
            model = m_model.group(1).strip() if m_model else ""
            if not model:
                err(f"AI marker '{who}' names no model; use '<tool> (<exact model>)'")
            elif model.lower() in GENERIC_MODELS:
                err(f"AI marker '{who}' doesn't name a specific model ('{model}'); give the exact model name/ID")
            elif model.lower() == "model not recorded":
                warn(f"AI marker '{who}': model not recorded; ask the human to supply it")
            else:
                ok(f"AI disclosure marker: {who}")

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

    # 3. Stroke widths (16 px rule), measured at the rendered 16 px size
    #    (a few old .16.svg variants are drawn on a 256 canvas).
    target = int(m.group(1)) if m else size
    if target == 16:
        lo, hi = STROKE_16
        px = 16 / vw
        widths = [(i, w * px) for i, w in stroke_widths(root)]
        bad = [(i, w) for i, w in widths if w < lo - 0.01 or w > hi + 0.01]
        raw = open(path, encoding="utf-8", errors="ignore").read()
        exc = re.search(r"<!--\s*luna:\s*stroke-exception:\s*(.*?)\s*-->", raw, re.S)
        if exc and not exc.group(1).strip():
            err("stroke-exception marker has no reason")
            exc = None
        if bad and exc:
            shapes = count_shapes(root)
            thin = [(i, w) for i, w in bad if w < lo - 0.01]
            too_thick = [(i, w) for i, w in bad if w > STROKE_16_EXCEPTION_MAX + 0.01]
            if shapes > SIMPLE_MAX_SHAPES:
                err(f"stroke exception declared, but the icon has {shapes} shapes (a very simple icon has at most {SIMPLE_MAX_SHAPES})")
            elif thin or too_thick:
                shown = ", ".join(f"{i}={w:.2f}" for i, w in (thin + too_thick)[:8])
                err(f"stroke(s) outside the exception range {lo:g}-{STROKE_16_EXCEPTION_MAX:g} px: {shown}")
            else:
                warn(f"stroke exception ({exc.group(1).strip()}): {len(bad)} stroke(s) up to "
                     f"{max(w for _, w in bad):.2f} px, {shapes} shapes; record it in ai-icon-log.md")
        elif bad:
            shown = ", ".join(f"{i}={w:.2f}" for i, w in bad[:8])
            err(f"{len(bad)} stroke(s) outside {lo:g}-{hi:g} px at 16x16: {shown}{' ...' if len(bad) > 8 else ''}")
        elif widths:
            plo, phi = STROKE_16_PREFERRED
            loose = [(i, w) for i, w in widths if w < plo - 0.01 or w > phi + 0.01]
            span = f"{min(w for _, w in widths):.2f}-{max(w for _, w in widths):.2f} px"
            if loose:
                shown = ", ".join(f"{i}={w:.2f}" for i, w in loose[:8])
                warn(f"{len(loose)} of {len(widths)} stroke(s) outside the preferred {plo:g}-{phi:g} px "
                     f"(allowed, but justify each): {shown}{' ...' if len(loose) > 8 else ''}")
            else:
                ok(f"{len(widths)} stroke(s), {span}, all in the preferred range")

    # 4. Colours.
    text = open(path, encoding="utf-8", errors="ignore").read()
    used = {c.lower() for c in re.findall(r"(?:fill|stroke|stop-color|flood-color)\s*[:=]\s*\"?\s*(#[0-9a-fA-F]{6})\b", text)}
    if "#ff00ff" in used:
        err("magenta #ff00ff found (legacy transparency key, never used in Luna)")
    off = sorted(c for c in used if c not in palette and c not in NEUTRAL_OK and not is_grey(c))
    if off:
        warn(f"{len(off)} colour(s) outside the Luna palette (fine for gradient in-betweens, check hue): {' '.join(off[:12])}{' ...' if len(off) > 12 else ''}")
    else:
        ok(f"{len(used)} colours, all palette or neutral")

    # 5. Size and position (icon-generation.md section 6.2): inside the
    #    content box, long side filling it, centred in it.
    if not shutil.which("inkscape"):
        warn("inkscape not found; skipped bounding-box check")
        return
    scale = (w / vw) if w else 1.0
    rb = rendered_bounds(path, size, scale)
    if rb is None:
        warn("could not measure the rendered artwork (needs Pillow and inkscape)")
        return
    # Page clipping (section 6.2): Inkscape exports only the page.
    outside = (rb["cut"] + rb["parked"]) / rb["total"]
    if rb["cut"]:
        # Pixels further out usually belong to the same cut-off shapes.
        err(f"visible artwork crosses the page edge and is cut off on export "
            f"({outside:.1%} of the visible artwork is outside the page)")
    elif rb["parked"]:
        warn(f"{outside:.1%} of the visible artwork lies outside the page and is never exported; "
             "delete leftover objects")
    if rb["on_page"] is None:
        err("no visible artwork inside the page")
        return
    bx, by, right, bottom = rb["on_page"]
    bw, bh = right - bx, bottom - by
    box = CONTENT.get(size, size * 46 / 48)
    unit = size / 48                       # one 48-grid pixel in canvas units
    # Accepted small variation (section 6.2): 0.5 px at 16 and 32, 1 px at 48,
    # one 48-grid pixel elsewhere. Applies to the size and to the box edges.
    tol = SIZE_TOLERANCE.get(size, unit)
    where = f"artwork bbox x={bx:.1f}..{right:.1f} y={by:.1f}..{bottom:.1f}"
    if bx < -tol or by < -tol or right > box + tol or bottom > box + tol:
        err(f"{where} exceeds content box 0..{box:g} by more than the accepted {tol:g} px")
    elif bx < -0.01 or by < -0.01 or right > box + 0.01 or bottom > box + 0.01:
        ok(f"{where} within 0..{box:g} (small overshoot, accepted)")
    else:
        ok(f"{where} within 0..{box:g}")
    long_side = max(bw, bh)
    raw = open(path, encoding="utf-8", errors="ignore").read()
    badge = re.search(r"<!--\s*luna:\s*size-exception:\s*(\S.*?)\s*-->", raw, re.S)
    report = warn if badge else err
    note = f" [size-exception: {badge.group(1)}]" if badge else ""
    # Required long side = the content box (15 at 16, 30 at 32, 46 at 48).
    if long_side < box - tol - 0.01:
        report(f"long side {long_side:.2f} is short of the required {box:g} px "
               f"(accepted down to {box - tol:g}; section 6.2){note}")
    elif long_side < box - 0.01:
        ok(f"long side {long_side:.2f}, within the accepted {tol:g} px of {box:g}")
    else:
        ok(f"long side {long_side:.2f} fills the content box ({box:g})")
    ctol = 0.75 if size == 16 else 1.5 * unit
    cx, cy = bx + bw / 2, by + bh / 2
    if abs(cx - box / 2) > ctol or abs(cy - box / 2) > ctol:
        warn(f"centre ({cx:.1f}, {cy:.1f}) is off the content-box centre ({box / 2:g}, {box / 2:g}) by more than {ctol:g}{note}")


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
