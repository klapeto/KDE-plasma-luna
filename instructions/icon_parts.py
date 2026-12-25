"""Build Luna icon SVGs from existing Luna artwork plus small drawn parts.

Written with AI assistance (Claude Code, Claude Opus 5.6 / claude-opus-5-6); see AI-DISCLOSURE.md.

A library for scripts that make many icons at once (instructions/batch-icons.md
shows a complete example). Run such a script from anywhere; paths are relative
to the repository. The scripts themselves are throwaway: keep them in a scratch
directory. Existing masters are only read, never changed.

    from icon_parts import *
    out = Output(OUT_DIR, agent='Claude Code (Claude Opus 5.6 / claude-opus-5-6)')
    out.folder('places/folder-build', 'apps/services')
    out.envelope('actions/mail/mail-queue', 'clock')

A PART is either the path of a master under icons-svg/ without ".svg"
('clock', 'actions/lock.16') or the name of a drawing made with define().

    define(name, defs, body)   a drawn part on a 100x100 canvas (see lg, rg, path)
    part(src, box, id, ...)    <g id=...> with the part scaled to fit box=(x, y, w, h)
    cast_shadow(obj, size, clip)  internal shadow for an object on another one (guide 5, rule 8)
    Output.save(name, size, groups)      write one SVG with marker and canvas
    Output.icon(name, groups48, groups16) write <name>.svg and <name>.16.svg
    Output.folder / coloured_folder / envelope   ready-made Luna layouts

Needs: inkscape, Pillow.
"""
import atexit, copy, datetime, math, os, re, shutil, subprocess, tempfile
import xml.etree.ElementTree as ET
from PIL import Image

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SVGS = os.path.join(REPO, 'icons-svg')
NS, XLINK = 'http://www.w3.org/2000/svg', 'http://www.w3.org/1999/xlink'
ET.register_namespace('', NS)
ET.register_namespace('xlink', XLINK)
SHAPES = ('path', 'rect', 'circle', 'ellipse', 'line', 'polyline', 'polygon')
STROKES_16 = (.3, 1)     # rendered stroke widths allowed in 16 px parts (guide 6.4)

# Shadows baked into some masters. They are left out of copies, because the
# final shadow comes from krita-shadow.py. Add new finds here.
BAKED_SHADOWS = {
    'actions/statistics': {'path950'},
    'actions/draw/draw-brush': {'path490'},
    'actions/error': {'path1069', 'circle906-1'},
    'actions/delete': {'g881'},
    'actions/key/key-change': {'path1387', 'g1520'},
    'actions/draw/edit-image': {'rect2471'},
    'actions/code/xmlNode': {'path29744'},
    'actions/selection/select-all': {'path1195'},
    'actions/tool-animator': {'path33124', 'path25808'},
    'actions/network/link': {'path1765', 'path2166'},
    'actions/network/edit-link': {'path1765', 'path1375'},
    'actions/clean': {'path1714'},
    'actions/player/media-default-album': {'path11261'},
    'actions/player/media-default-track': {'path1688'},
    'actions/shuffle': {'path985'},
    'actions/sort/queue': {'path2340'},
    'devices/peripherials': {'path2579', 'path177769'},
    'speedometer': {'path1058'},
    'actions/network/connect': {'path2238'},
    'mime/zip-file': {'path925', 'path32954'},
    'actions/shared': {'path1455'},
    'actions/cut': {'path911'},
    'actions/cut.16': {'path1238'},
    'actions/graphs/labplot-xy-plot-two-axes': {'rect9057'},
    'actions/localization/set-language': {'path1749', 'path1189'},
    'categories/education-': {'path1394'},
    'categories/education-language': {'path1394'},
}

_tmp = tempfile.mkdtemp(prefix='luna-parts-')
atexit.register(shutil.rmtree, _tmp, True)
_drawn, _bbox, _count = {}, {}, [0]


def _q(tag):
    return f'{{{NS}}}{tag}'


# --- drawing helpers -------------------------------------------------------

def lg(id, *stops, x1=0, y1=0, x2=0, y2=1):
    """Linear gradient; stops are (offset, colour) or (offset, colour, opacity)."""
    s = ''.join(f'<stop offset="{t[0]}" style="stop-color:{t[1]};stop-opacity:{t[2] if len(t) > 2 else 1}"/>' for t in stops)
    return f'<linearGradient id="{id}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}">{s}</linearGradient>'


def rg(id, *stops, cx=.35, cy=.3, r=.8):
    """Radial gradient, lit from the upper left by default."""
    s = ''.join(f'<stop offset="{o}" style="stop-color:{c};stop-opacity:1"/>' for o, c in stops)
    return f'<radialGradient id="{id}" cx="{cx}" cy="{cy}" r="{r}">{s}</radialGradient>'


def path(d, fill='none', stroke=None, w=2.2, extra=''):
    return (f'<path d="{d}" style="fill:{fill};stroke:{stroke or "none"};stroke-width:{w};'
            f'stroke-linejoin:round;stroke-linecap:round{extra}"/>')


def define(name, defs, body):
    """Register a drawn part on a 100x100 canvas, usable wherever a master path is."""
    _drawn[name] = (defs, body)
    for k in [k for k in _bbox if k[0] == name]:
        del _bbox[k]


def group(id, body, defs=''):
    """<g id=...> drawn directly in the coordinates of the final canvas."""
    g = ET.fromstring(f'<g xmlns="{NS}" id="{id}">' + (f'<defs>{defs}</defs>' if defs else '') + body + '</g>')
    return g


# --- reading masters -------------------------------------------------------

def _root(src):
    if src in _drawn:
        d, b = _drawn[src]
        return ET.fromstring(f'<svg xmlns="{NS}" viewBox="0 0 100 100"><defs>{d}</defs>{b}</svg>')
    f = os.path.join(SVGS, src + '.svg')
    if '<text' in open(f, encoding='utf-8').read():      # letters must become paths (guide 6.1)
        g = os.path.join(_tmp, re.sub(r'\W', '_', src) + '-paths.svg')
        if not os.path.exists(g):
            subprocess.run(['inkscape', f, '--export-text-to-path', '--export-plain-svg', '-o', g], capture_output=True)
        f = g
    return ET.parse(f).getroot()


def load(src, drop=()):
    """(clean svg root, viewBox) without editor data, hidden, dropped or unused elements."""
    r = _root(src)
    drop = set(drop) | BAKED_SHADOWS.get(src, set())

    def clean(e):
        for c in list(e):
            t = c.tag if isinstance(c.tag, str) else ''
            if (not t.startswith(f'{{{NS}}}') or t in (_q('metadata'), _q('title'), _q('desc'))
                    or c.get('id') in drop or 'display:none' in (c.get('style') or '')):
                e.remove(c)
                continue
            clean(c)
        for k in list(e.attrib):
            if k.startswith('{') and not k.startswith(f'{{{XLINK}}}'):
                del e.attrib[k]
        if e.text and not e.text.strip():
            e.text = None
        if e.tail and not e.tail.strip():
            e.tail = None
    clean(r)
    while True:                                          # drop gradients nothing refers to
        used = set(re.findall(r'#([^\s")\'&;]+)', ET.tostring(r, encoding='unicode')))
        dead = [(d, c) for d in r.iter(_q('defs')) for c in d if c.get('id') not in used]
        if not dead:
            break
        for d, c in dead:
            d.remove(c)
    vb = r.get('viewBox') or '0 0 %s %s' % tuple(re.sub('[a-z]', '', r.get(k)) for k in ('width', 'height'))
    return r, [float(x) for x in re.split(r'[ ,]+', vb.strip())]


def _prefix(r, p):
    s = ET.tostring(r, encoding='unicode')
    s = re.sub(r'(\sid=")', r'\g<1>' + p, s)
    s = re.sub(r'url\((?:&quot;|\'|")?#([^)"\'&]+)(?:&quot;|\'|")?\)', rf'url(#{p}\1)', s)
    return ET.fromstring(re.sub(r'(href=")#', r'\1#' + p, s))


def bbox(src, drop=()):
    """Visible bounding box (x, y, w, h) of a part in its own units, measured by rendering it."""
    k = (src, tuple(sorted(drop)))
    if k not in _bbox:
        r, vb = load(src, drop)
        r.set('width', str(vb[2]))
        r.set('height', str(vb[3]))
        f = os.path.join(_tmp, f'bbox{len(_bbox)}')
        ET.ElementTree(r).write(f + '.svg')
        for _ in range(3):                               # Inkscape fails now and then under load
            subprocess.run(['inkscape', f + '.svg', '-w', '600', '-o', f + '.png'], capture_output=True)
            if os.path.exists(f + '.png'):
                break
        else:
            raise RuntimeError(f'Inkscape could not render part {src}')
        a = Image.open(f + '.png').convert('RGBA').split()[3].point(lambda v: 255 if v > 40 else 0).getbbox()
        u = vb[2] / 600
        _bbox[k] = (vb[0] + a[0] * u, vb[1] + a[1] * u, (a[2] - a[0]) * u, (a[3] - a[1]) * u)
    return _bbox[k]


# --- transforms and strokes ------------------------------------------------

def _scale(transform):
    """Mean scale factor of a transform attribute."""
    k = 1
    for f, a in re.findall(r'(\w+)\s*\(([^)]*)\)', transform or ''):
        a = [float(x) for x in re.findall(r'[-+.\deE]+', a)]
        if f == 'matrix':
            k *= math.sqrt(abs(a[0] * a[3] - a[1] * a[2]))
        elif f == 'scale':
            k *= math.sqrt(abs(a[0] * a[-1]))
    return k


def _style(e):
    return {k.strip(): v.strip() for k, v in (x.split(':', 1) for x in (e.get('style') or '').split(';') if ':' in x)}


def _set_style(e, d):
    e.set('style', ';'.join(f'{k}:{v}' for k, v in d.items()))


def _clamp(e, k, lo, hi, width=None, stroke=None):
    if e.tag == _q('defs'):
        return
    k *= _scale(e.get('transform'))
    d = _style(e)
    width = d.get('stroke-width') or e.get('stroke-width') or width
    stroke = d.get('stroke') or e.get('stroke') or stroke
    if e.tag.split('}')[1] in SHAPES and stroke and stroke != 'none':
        w = float(re.match(r'[\d.eE+-]+', width or '1')[0]) * k
        if w > 0 and not lo <= w <= hi:
            d['stroke-width'] = f'{min(hi, max(lo, w)) / k:.5g}'
            e.attrib.pop('stroke-width', None)
            _set_style(e, d)
    for c in e:
        _clamp(c, k, lo, hi, width, stroke)


# --- placing parts ---------------------------------------------------------

def recolour(g, table):
    """Copy of an element with colours replaced: {'#cc9900': '#003399', ...} (lower case)."""
    s = ET.tostring(g, encoding='unicode')
    return ET.fromstring(re.sub(r'#[0-9a-f]{6}\b', lambda m: table.get(m[0], m[0]), s))


def silver(g, lighten=0):
    """Silver copy of an element ("partly", "inactive"). lighten 0..1 for dark or red originals."""
    def f(m):
        r, gr, b = (int(m[1][i:i + 2], 16) for i in (0, 2, 4))
        y = (.35 * r + .5 * gr + .15 * b) / 255
        y = y ** 1.15 * .95 if y < .5 else y
        if y > .3:
            y += (1 - y) * lighten
        v = min(255, int(y * 255))
        return '#%02x%02x%02x' % (v, v, min(255, v + 14))
    return ET.fromstring(re.sub(r'#([0-9a-f]{6})\b', f, ET.tostring(g, encoding='unicode')))


def part(src, box, id, align=(.5, .5), rot=0, flip=False, drop=(), colours=None, strokes=None):
    """The part as <g id=...>, scaled (never stretched) so its visible shape fits box.

    align    where it sits in the spare room of the box: (0, 0) upper left .. (1, 1) lower right
    rot      degrees clockwise;  flip  mirror left-right
    drop     ids of elements of the source to leave out
    colours  replacement table, see recolour()
    strokes  (min, max) rendered stroke width; use STROKES_16 on a 16 px canvas
    """
    r, _ = load(src, drop)
    bx, by, bw, bh = bbox(src, drop)
    x, y, w, h = box
    c, s = abs(math.cos(math.radians(rot))), abs(math.sin(math.radians(rot)))
    tw, th = bw * c + bh * s, bw * s + bh * c
    k = min(w / tw, h / th)
    cx = x + tw * k / 2 + (w - tw * k) * align[0]
    cy = y + th * k / 2 + (h - th * k) * align[1]
    _count[0] += 1
    r = _prefix(r, f'{id}{_count[0]}-')
    if colours:
        r = recolour(r, colours)
    g = ET.Element(_q('g'), {'id': id})
    i = ET.SubElement(g, _q('g'), {'transform':
        f'translate({cx:.4f},{cy:.4f})' + (f' rotate({rot})' if rot else '')
        + f' scale({-k if flip else k:.5f},{k:.5f}) translate({-(bx + bw / 2):.4f},{-(by + bh / 2):.4f})'})
    for a in ('style', 'fill', 'stroke'):
        if r.get(a):
            i.set(a, r.get(a))
    i.extend(list(r))
    if strokes:
        _clamp(g, 1, *strokes)
    return g


# Internal shadow of an object that lies on another one (guide 5, rule 8).
# Per canvas: (right, down, blur, opacity).
SHADOW = {48: (1, .75, .7, .5), 16: (.5, .4, .25, .5)}


def cast_shadow(obj, size=48, clip=None, soft_light=False, id=None):
    """The internal shadow of obj, a <g> from part() or group(). Put it right before obj.

    It is obj's silhouette in black, moved to the lower right and slightly blurred.
    clip        path data of the object underneath, in canvas units: the shadow must
                not fall outside it
    soft_light  a sharp silhouette in soft light, as in mime/theme-file. It only shows
                on coloured surfaces: on white, soft light has no effect
    """
    dx, dy, blur, alpha = SHADOW[size]
    _count[0] += 1
    p = f'shadow{_count[0]}-'
    c = _prefix(copy.deepcopy(obj), p)
    for up in list(c.iter()):
        for e in list(up):
            if e.tag.split('}')[-1] in ('linearGradient', 'radialGradient', 'filter'):
                up.remove(e)
    for e in c.iter():
        d = _style(e)
        for a in ('fill', 'stroke'):
            v = d.get(a) or e.get(a)
            if v and v != 'none':
                d[a] = '#000000'
                e.attrib.pop(a, None)
        for a in ('mix-blend-mode', 'filter'):
            d.pop(a, None)
            e.attrib.pop(a, None)
        if d:
            _set_style(e, d)
    c.set('transform', f'translate({dx},{dy})')
    c.attrib.pop('id', None)
    defs = f'<clipPath id="{p}clip"><path d="{clip}"/></clipPath>' if clip else ''
    if not soft_light:
        defs += (f'<filter id="{p}blur" x="-.2" y="-.2" width="1.4" height="1.4">'
                 f'<feGaussianBlur stdDeviation="{blur}"/></filter>')
    g = group(id or f'{obj.get("id")}-shadow', '', defs)
    if clip:
        g.set('clip-path', f'url(#{p}clip)')
    if soft_light:
        g.set('style', 'mix-blend-mode:soft-light')
    else:
        c.set('style', f'filter:url(#{p}blur);opacity:{alpha}')
    g.append(c)
    return g


def _variant(src):
    """The .16 master of a part if Luna has one, else the part itself."""
    return src + '.16' if os.path.exists(os.path.join(SVGS, src + '.16.svg')) else src


# Tones of Luna's gold folder: outline, dark, mid, light, pale, near white
FOLDER_TONES = {'#cc9900': 0, '#996600': 0, '#ffcc66': 1, '#d3a03a': 1, '#ffd47d': 2, '#f8c55f': 2,
                '#ffd46e': 2, '#ffe680': 3, '#ffff99': 3, '#ffffda': 4, '#fbf2be': 4, '#fffcf5': 5, '#fffffa': 5}


class Output:
    """Writes SVGs under `root` (normally a scratch directory; copy to icons-svg/ when they pass)."""

    def __init__(self, root, agent, date=None):
        """agent: '<tool> (<model name> / <model id>)', as AI-DISCLOSURE.md requires."""
        if not re.search(r'\(.+\)', agent):
            raise ValueError('agent must name the tool and the exact model: "<tool> (<model> / <id>)"')
        self.root = root
        self.mark = (f'<!-- AI: created by {agent} on {date or datetime.date.today().isoformat()}; '
                     'see instructions/ai-icon-log.md -->')

    def save(self, name, size, groups, comment=''):
        """Write <root>/<name>.svg. comment: e.g. a '<!-- luna: stroke-exception: ... -->' line."""
        r = ET.Element(_q('svg'), {'width': str(size), 'height': str(size), 'viewBox': f'0 0 {size} {size}', 'version': '1.1'})
        defs = ET.SubElement(r, _q('defs'), {'id': 'defs'})
        r.extend(copy.deepcopy(list(groups)))
        for p in list(r.iter()):
            for c in list(p):
                if c.tag == _q('defs') and c is not defs:
                    defs.extend(list(c))
                    p.remove(c)
        ET.indent(r, ' ')
        s = ET.tostring(r, encoding='unicode')
        i = s.index('>') + 1
        f = os.path.join(self.root, name + '.svg')
        os.makedirs(os.path.dirname(f), exist_ok=True)
        with open(f, 'w', encoding='utf-8') as o:
            o.write('<?xml version="1.0" encoding="UTF-8"?>\n' + s[:i] + '\n' + self.mark
                    + ('\n' + comment if comment else '') + s[i:] + '\n')

    def icon(self, name, groups48, groups16=None):
        self.save(name, 48, groups48)
        if groups16:
            self.save(name + '.16', 16, groups16)

    # --- ready-made layouts ---

    def folder(self, name, src=None, src16=None, objects=None, objects16=None, veil=.38,
               box=(17, .3, 27, 30), box16=(4.6, 4.2, 10.4, 10.8), **kw):
        """Open folder with an object behind the translucent front (like places/my-music);
        at 16 px the closed folder with the object uncovered at the lower right.

        Give one part `src` (kw goes to part()), or lists of groups for several objects.
        A rotated or very wide object may need another box to reach the 45 px minimum."""
        id = name.rsplit('/', 1)[-1].split('-', 1)[-1]
        kw16 = {k: v for k, v in kw.items() if k != 'rot'}
        objects = objects or [part(src, box, id, **{'align': (.5, 0), **kw})]
        objects16 = objects16 or [part(src16 or _variant(src), box16, id, strokes=STROKES_16, **{'align': (.5, 1), **kw16})]
        r, vb = load('places/my-music')
        ch = {c.get('id'): c for c in r}
        def grp(gid, els):
            g = ET.Element(_q('g'), {'id': gid})
            ET.SubElement(g, _q('g'), {'transform': f'scale({48 / vb[2]})'}).extend(els)
            return g
        cover = copy.deepcopy(ch['path46749'])
        cover.set('id', 'front-veil')
        _set_style(cover, {**_style(cover), 'opacity': str(veil)})
        back = _prefix(grp('back', [r.find(_q('defs')), ch['g951'], ch['path46749']]), 'folder-')
        front = _prefix(grp('front', [cover, ch['path116232'], ch['path1652-8'], ch['path1650-9']]), 'folder-')
        f16 = part('places/folder-closed.16', (.02, .02, 13.2, 13.2), 'folder', align=(0, 0), strokes=STROKES_16)
        self.icon(name, [back] + objects + [front], [f16] + objects16)

    def coloured_folder(self, name, tones):
        """Closed folder in another hue. tones: outline, dark, mid, light, pale, near white."""
        t = {k: tones[i] for k, i in FOLDER_TONES.items()}
        self.icon(name, [part('places/folder-closed', (0, .2, 46, 46), 'folder', colours=t)],
                  [part('places/folder-closed.16', (0, 0, 15, 15), 'folder', colours=t, strokes=STROKES_16)])

    def envelope(self, name, src=None, src16=None, badges=None, badges16=None,
                 box=(20.5, 19.5, 25.5, 26.5), box16=(6.2, 6, 8.8, 9), **kw):
        """Closed envelope at the upper left with a badge at the lower right (like mail-replied)."""
        id = (src or 'badge').rsplit('/', 1)[-1]
        kw = {'align': (1, 1), **kw}
        badges = badges or [part(src, box, id, **kw)]
        badges16 = badges16 or [part(src16 or _variant(src), box16, id, strokes=STROKES_16, **kw)]
        e = 'status/mail/mail-unread'
        self.icon(name, [part(e, (0, .1, 40, 30), 'envelope', align=(0, 0))] + badges,
                  [part(e + '.16', (0, 0, 13, 10), 'envelope', align=(0, 0), strokes=STROKES_16)] + badges16)
