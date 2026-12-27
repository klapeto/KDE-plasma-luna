#!/usr/bin/env python3
"""Per-shape shadows: keep objects marked class="no-shadow" free of the PNG shadow.

Written with AI assistance (Claude Code, Claude Opus 5.6 / claude-opus-5-6); see AI-DISCLOSURE.md.

Used by render-icon.sh, not by hand (icon-generation.md section 7.3). It draws no
shadow itself: krita-shadow.py renders each layer, this script only cuts the SVG
into layers and stacks the finished PNGs in drawing order.

    shadow_layers.py split MASTER.svg DIR SIZE...
                                            (SIZE: those that get a shadow) write DIR/<n>.svg (and size variants), print one
                                            line: flat or solid for each layer n = 0, 1, ...
                                            Prints nothing when no object is marked.
    shadow_layers.py merge DIR ICON OUT SIZE...
                                            stack DIR/<n>/<S>x<S>/ICON.png into OUT/<S>x<S>/ICON.png

Needs: Pillow (merge only).
"""
import glob
import os
import re
import sys
import xml.etree.ElementTree as ET

MARK = 'no-shadow'
DRAWN = {'g', 'a', 'path', 'rect', 'circle', 'ellipse', 'line', 'polyline', 'polygon', 'use', 'image', 'text', 'switch'}


def marked(e):
    return MARK in (e.get('class') or '').split()


def units(e, out):
    """Collect (is_flat, element) in drawing order; a group is opened only if something in it is marked."""
    for c in e:
        if not isinstance(c.tag, str) or c.tag.rpartition('}')[2] not in DRAWN:
            continue
        if marked(c):
            out.append((True, c))
        elif any(marked(d) for d in c.iter()):
            units(c, out)
        else:
            out.append((False, c))
    return out


def layers(path):
    """[(is_flat, svg text)], neighbours of the same kind joined."""
    kinds = []
    for flat, _ in units(ET.parse(path).getroot(), []):
        if not kinds or kinds[-1] != flat:
            kinds.append(flat)
    result = []
    for n, kind in enumerate(kinds):
        root, run, last = ET.parse(path).getroot(), -1, None
        for flat, e in units(root, []):
            if flat != last:
                run, last = run + 1, flat
            if run != n:
                e.set('style', re.sub(r'(^|;)\s*display\s*:[^;]*', '', e.get('style') or '') + ';display:none')
        result.append((kind, ET.tostring(root, encoding='unicode')))
    return result


def split(master, out, sizes):
    stem = master[:-4]
    files = {'': master}
    for f in glob.glob(glob.escape(stem) + '.*.svg'):
        if m := re.fullmatch(r'\.\d+', f[len(stem):-4]):
            files[m[0]] = f
    if not any(marked(e) for f in files.values() for e in ET.parse(f).getroot().iter()):
        return
    parts = {v: layers(f) for v, f in files.items()}
    kinds = [k for k, _ in parts['']]
    os.makedirs(out, exist_ok=True)
    drawn_from = {s: min((v for v in files if v and int(v[1:]) >= int(s)), key=lambda v: int(v[1:]), default='') for s in sizes}
    for v, p in parts.items():
        if [k for k, _ in p] != kinds:
            if used := [s for s, d in drawn_from.items() if d == v]:
                sys.exit(f'{files[v]}: mark the same objects as in {master}, or use --no-shadow-at {",".join(used)}')
            continue             # the shadow is left out at its sizes, so its layers are never merged
        for n, (_, text) in enumerate(p):
            with open(os.path.join(out, f'{n}{v}.svg'), 'w', encoding='utf-8') as f:
                f.write(text)
    print(' '.join('flat' if k else 'solid' for k in kinds))


def merge(tmp, icon, out, sizes):
    from PIL import Image
    count = len(glob.glob(os.path.join(tmp, '[0-9]*/')))
    for s in sizes:
        im = None
        for n in range(count):
            top = Image.open(f'{tmp}/{n}/{s}x{s}/{icon}.png').convert('RGBA')
            im = Image.alpha_composite(im, top) if im else top
        im.save(f'{out}/{s}x{s}/{icon}.png')


if __name__ == '__main__':
    if len(sys.argv) > 4 and sys.argv[1] == 'split':
        split(sys.argv[2], sys.argv[3], sys.argv[4:])
    elif len(sys.argv) > 5 and sys.argv[1] == 'merge':
        merge(*sys.argv[2:5], sys.argv[5:])
    else:
        sys.exit(__doc__)
