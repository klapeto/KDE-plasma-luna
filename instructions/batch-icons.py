#!/usr/bin/env python3
"""Work through one batch of instructions/missing-icons.md.

Written with AI assistance (Claude Code, Claude Opus 5.6 / claude-opus-5-6); see AI-DISCLOSURE.md.

Usage (from the repository root; BATCH is an ID such as D03 or A01):
    batch-icons.py show   BATCH               icons, references and aliases of the batch
    batch-icons.py refs   BATCH -o SHEET.png  picture of the Breeze references
    batch-icons.py parts  WORD... -o SHEET.png  picture of the Luna masters whose path contains a word
    batch-icons.py sheet  DIR -o SHEET.png    all SVGs in DIR at 128, 32 (enlarged) and 16 px (enlarged)
    batch-icons.py check  SVG|DIR...          check-icon.py --ai on all of them, 4 at a time
    batch-icons.py render BATCH --svg-dir D [--map ICON=SVG ...] [--flat ICON[=SIZES] ...]
                                              render-icon.sh for each icon that has icons-svg/D/<name>.svg,
                                              strictly one at a time; skips finished icons unless --force.
                                              --flat: no shadow at these sizes (default 16,22,24,32), for
                                              icons that the shadow makes blurry there; ICON=all: at no
                                              size, for only simple lines or plain letters (guide 7.3)
    batch-icons.py link   BATCH [--to NAME=TARGET ...] [--skip NAME ...] [-n]
                                              make the aliases. --to points a name elsewhere, e.g. an icon
                                              that needs no drawing. Never overwrites anything. -n = dry run
    batch-icons.py verify BATCH [-o SHEET.png]  check-icon.py --png on every name; sheet of the results
    batch-icons.py done   BATCH               tick the batch off in missing-icons.md

Names are <context>/<icon-name>. See instructions/batch-icons.md for the procedure.
Needs: inkscape, Pillow; Krita for render (see icon-generation.md section 7.2).
"""
import argparse, contextlib, glob, os, re, shutil, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, ImageDraw

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LIST = 'instructions/missing-icons.md'
LUNA = 'home/dot-local/icons/Luna'
BREEZE = '/usr/share/icons/breeze'
SIZES = (512, 256, 128, 96, 64, 48, 32, 24, 22, 16)
BG = '#ece9d8'


def section(batch):
    """(text before, lines of the batch, text after)"""
    s = open(LIST, encoding='utf-8').read()
    m = re.search(rf'^## {re.escape(batch)}: .*?(?=^## |\Z)', s, re.S | re.M)
    if not m:
        sys.exit(f'{LIST} has no batch {batch}')
    return s[:m.start()], m[0], s[m.end():]


def parse(batch):
    """[(icon or target, Breeze reference or None, [aliases])], names with context."""
    out = []
    for l in section(batch)[1].splitlines():
        m = re.match(r'- \[.\] `([^`]+)`(.*)', l)
        if not m:
            continue
        icon, rest = m.groups()
        ref = re.match(r' \(`([^`]+)`\)', rest)
        if ' <- ' in rest:
            names = re.split(r' \*\*\[choose\]| \(target has', rest.split(' <- ')[1])[0]
        else:
            a = re.search(r'; aliases: ([^;]*)', rest)
            names = a[1] if a else ''
        ctx = icon.split('/')[0]
        out.append((icon, ref and ref[1], [n if '/' in n else f'{ctx}/{n}' for n in names.strip().split(', ') if n]))
    return out


def png(name, size=48):
    return f'{LUNA}/{size}x{size}/{name}.png'


def export(jobs):
    """[(svg, size, png)] in one Inkscape; retries single files that failed."""
    cmds = ''.join(f'file-open:{s}; export-width:{w}; export-filename:{p}; export-do; file-close\n' for s, w, p in jobs)
    subprocess.run(['inkscape', '--shell'], input=cmds, text=True, capture_output=True)
    for s, w, p in jobs:
        if not os.path.exists(p):
            subprocess.run(['inkscape', s, '-w', str(w), '-o', p], capture_output=True)
        if not os.path.exists(p):
            print('could not export', s, file=sys.stderr)


def sheet(cells, out, cols=10, cell=128):
    """cells: [(label, png, integer enlargement)]"""
    if not cells:
        sys.exit('nothing to show')
    w, h = cell + 14, cell + 22
    im = Image.new('RGB', (cols * w, -(-len(cells) // cols) * h), BG)
    d = ImageDraw.Draw(im)
    for i, (label, f, k) in enumerate(cells):
        x, y = i % cols * w + 7, i // cols * h + 4
        if os.path.exists(f):
            p = Image.open(f).convert('RGBA')
            p = p.resize((p.width * k, p.height * k), Image.NEAREST)
            im.paste(p, (x + (cell - p.width) // 2, y + (cell - p.height) // 2), p)
        d.text((x, y + cell + 2), label[-23:], fill='#000000')
    im.save(out)
    print(f'{out}: {len(cells)} pictures')


def cmd_show(a):
    items = parse(a.batch)
    for icon, ref, names in items:
        have = ' [exists]' if os.path.lexists(png(icon)) else ''
        print(f'{icon}{have}' + (f'  ref {BREEZE}/{ref}' if ref else '') + (f'\n    aliases: {", ".join(names)}' if names else ''))
    print(f'{len(items)} lines, {sum(len(n) for _, _, n in items)} aliases')


def cmd_refs(a):
    with tempfile.TemporaryDirectory() as t:
        items = [(i, r) for i, r, _ in parse(a.batch) if r]
        if not items:
            sys.exit(f'{a.batch} has no references (alias batch)')
        export([(f'{BREEZE}/{r}', 96, f'{t}/{n}.png') for n, (i, r) in enumerate(items)])
        sheet([(i.split('/')[1], f'{t}/{n}.png', 1) for n, (i, r) in enumerate(items)], a.output, cell=100)


def cmd_parts(a):
    found = sorted(f for f in glob.glob('icons-svg/**/*.svg', recursive=True)
                   if any(w.lower() in f[10:].lower() for w in a.words))
    if len(found) > 150:
        sys.exit(f'{len(found)} masters match; use longer words')
    print('\n'.join(f[10:-4] for f in found))
    with tempfile.TemporaryDirectory() as t:
        export([(f, 96, f'{t}/{n}.png') for n, f in enumerate(found)])
        sheet([(f[10:-4], f'{t}/{n}.png', 1) for n, f in enumerate(found)], a.output, cell=100)


def svgs(paths):
    return sorted({f for p in paths for f in (glob.glob(f'{p}/**/*.svg', recursive=True) if os.path.isdir(p) else [p])})


def cmd_sheet(a):
    files = svgs([a.dir])
    big = [f for f in files if not re.search(r'\.\d+\.svg$', f)]
    with tempfile.TemporaryDirectory() as t:
        jobs, cells = [], {128: [], 32: [], 16: []}
        for n, f in enumerate(big):
            label = os.path.basename(f)[:-4]
            for s, k in ((128, 1), (32, 3), (16, 6)):
                v = [x for x in (32, 24, 16) if x >= s and os.path.exists(f'{f[:-4]}.{x}.svg')]
                jobs.append((f'{f[:-4]}.{min(v)}.svg' if v else f, s, f'{t}/{n}-{s}.png'))
                cells[s].append((label, f'{t}/{n}-{s}.png', k))
        export(jobs)
        pad = [('', '', 1)] * (-len(big) % 10)
        sheet(cells[128] + pad + cells[32] + pad + cells[16], a.output)


def run_check(args):
    r = subprocess.run([sys.executable, 'instructions/check-icon.py', *args], capture_output=True, text=True)
    return r.stdout + r.stderr


def cmd_check(a):
    files = svgs(a.svg)
    if not files:
        sys.exit('no SVGs found')
    def one(f):
        out = run_check(['--ai', f])
        return f, run_check(['--ai', f]) if 'could not measure' in out else out
    with ThreadPoolExecutor(4) as ex:
        res = list(ex.map(one, files))
    bad = 0
    for f, out in res:
        lines = [l for l in out.splitlines() if re.match(r'\s+(ERROR|warn)', l)]
        err = [l for l in lines if 'ERROR' in l or 'could not measure' in l]
        bad += bool(err) or 'error(s)' not in out
        show = lines if a.warnings else err + [l for l in lines if 'centre' in l]
        if show or 'error(s)' not in out:
            print(f, *(show or [out]), sep='\n')
    print(f'{len(files)} SVGs, {bad} with errors' + ('' if a.warnings else ' (stroke and colour warnings hidden; --warnings shows them)'))
    sys.exit(bool(bad))


@contextlib.contextmanager
def krita():
    """Environment for render-icon.sh. Unpacks a local Krita AppImage once, so that it
    needn't be mounted for every icon (mounting also fails on some systems)."""
    env = dict(os.environ)
    images = [env['KRITA_APPIMAGE']] if env.get('KRITA_APPIMAGE') else [
        f for p in ('*', '*/*') for f in glob.glob(os.path.expanduser(f'~/{p}')) if re.search(r'/krita-[^/]*-x86_64\.AppImage$', f)]
    if (shutil.which('kritarunner') and not env.get('KRITA_APPIMAGE')) or not images:
        yield env                                        # render-icon.sh finds or downloads it
        return
    image = max(images, key=lambda f: [int(x) for x in re.findall(r'\d+', os.path.basename(f))])
    with tempfile.TemporaryDirectory(prefix='luna-krita-') as t:
        shutil.copy(image, f'{t}/krita.AppImage')
        os.chmod(f'{t}/krita.AppImage', 0o755)
        subprocess.run(['./krita.AppImage', '--appimage-extract'], cwd=t, stdout=subprocess.DEVNULL, check=True)
        os.remove(f'{t}/krita.AppImage')
        m = f'{t}/squashfs-root/usr'
        os.mkdir(f'{t}/bin')
        with open(f'{t}/bin/kritarunner', 'w') as f:
            f.write(f'#!/bin/sh\nexec env PYTHONHOME="{m}" LD_LIBRARY_PATH="{m}/lib" QT_PLUGIN_PATH="{m}/plugins" '
                    f'PYTHONPATH="{REPO}/instructions:{m}/lib/krita-python-libs" "{m}/bin/kritarunner" "$@"\n')
        os.chmod(f'{t}/bin/kritarunner', 0o755)
        env.pop('KRITA_APPIMAGE', None)
        env['PATH'] = f'{t}/bin:{env["PATH"]}'
        print('Krita:', image, '(unpacked to a temporary directory)', flush=True)
        yield env


def pairs(values):
    return dict(v.split('=', 1) for v in values or [])


def cmd_render(a):
    special, jobs, none = pairs(a.map), [], []
    flat = {k: v or '16,22,24,32' for k, _, v in (f.partition('=') for f in a.flat or [])}
    if unknown := set(flat) - {i for i, _, _ in parse(a.batch)}:
        sys.exit(f'--flat: not in this batch: {", ".join(sorted(unknown))}')
    for icon, _, _ in parse(a.batch):
        svg = special.get(icon, f'{a.svg_dir}/{icon.split("/")[1]}')
        if not os.path.exists(f'icons-svg/{svg}.svg'):
            none.append(icon)
        elif a.force or not all(os.path.exists(png(icon, s)) for s in SIZES):
            jobs.append((svg, icon))
    if none:
        print('no master, not rendered:', ', '.join(none))
    links = [i for _, i in jobs if any(os.path.islink(png(i, s)) for s in SIZES)]
    if links:
        sys.exit(f'these are links; rendering would overwrite their targets: {", ".join(links)}')
    failed = []
    if jobs:
        with krita() as env:
            for svg, icon in jobs:                       # never in parallel: Krita shows error dialogs
                for _ in range(2):
                    r = subprocess.run(['instructions/render-icon.sh', *(['--black'] if a.black else []),
                                        *([] if icon not in flat else ['--no-shadow'] if flat[icon] == 'all' else ['--no-shadow-at', flat[icon]]), svg, icon],
                                       env=env, capture_output=True, text=True, stdin=subprocess.DEVNULL)
                    if r.returncode == 0:
                        break
                else:
                    failed.append(icon)
                    print('FAILED', icon, (r.stdout + r.stderr)[-600:], flush=True)
                    if len(failed) == 3 and len(failed) == jobs.index((svg, icon)) + 1:
                        sys.exit('the first three all failed; stopping')
    print(f'{len(jobs) - len(failed)} rendered, {len(failed)} failed')
    sys.exit(bool(failed))


def cmd_link(a):
    to, skip, todo = pairs(a.to), set(a.skip or []), []
    items = parse(a.batch)
    known = {n for i, _, names in items for n in [i, *names]}
    if (set(to) | skip) - known:
        sys.exit(f'not in {a.batch}: {", ".join(sorted((set(to) | skip) - known))}')
    for icon, _, names in items:
        if icon in to:
            todo.append((icon, to[icon]))
        todo += [(n, to.get(n) or to.get(icon) or icon) for n in names if n not in skip]
    plan, problems, partial = [], [], []
    for name, target in todo:
        (c, n), (tc, tn) = name.split('/'), target.split('/')
        rel = (tn if c == tc else f'../{tc}/{tn}') + '.png'
        sizes = [s for s in SIZES if os.path.exists(png(target, s))]
        if not sizes:
            problems.append(f'{name}: target {target} does not exist')
            continue
        if len(sizes) < len(SIZES):
            partial.append(f'{name} -> {target} ({len(sizes)} sizes)')
        for s in sizes:
            p = png(name, s)
            if os.path.islink(p) and os.readlink(p) == rel:
                continue
            if os.path.lexists(p):
                problems.append(f'{p} already exists')
            else:
                plan.append((rel, p))
    if problems:
        sys.exit('nothing linked:\n' + '\n'.join(problems))
    if not a.dry_run:
        for rel, p in plan:
            os.symlink(rel, p)
    if partial:
        print('targets without all ten sizes:', *partial, sep='\n  ')
    print('For the log:', '; '.join(f'{n}.png -> {t}.png' for n, t in todo))
    print(f'{len(todo)} aliases, {len(plan)} links {"to make (dry run)" if a.dry_run else "made"}')


def cmd_verify(a):
    items = parse(a.batch)
    names = [n for i, _, al in items for n in [i, *al]]
    chunks = [names[i:i + 14] for i in range(0, len(names), 14)]
    with ThreadPoolExecutor(3) as ex:
        out = ''.join(ex.map(lambda c: run_check([x for n in c for x in ('--png', n)]), chunks))
    n = sum(int(x) for x in re.findall(r'(\d+) error\(s\)', out))
    ran = len(re.findall(r'error\(s\)', out))
    if n or ran < len(chunks):
        print(out)
    if a.output:
        show = [i for i, _, _ in items]
        pad = [('', '', 1)] * (-len(show) % 14)
        sheet([(i.split('/')[1], png(i), 1) for i in show] + pad + [(i.split('/')[1], png(i, 16), 4) for i in show],
              a.output, cols=14, cell=72)
    print(f'{len(names)} names, {n} errors')
    sys.exit(bool(n) or ran < len(chunks))


def cmd_done(a):
    absent = [n for i, _, al in parse(a.batch) for n in [i, *al] if not os.path.exists(png(n))]
    if absent and not a.force:
        sys.exit(f'still missing ({len(absent)}; --force ticks the rest off anyway): {", ".join(absent)}')
    before, mid, after = section(a.batch)
    gone = set(absent)
    mid = '\n'.join(l.replace('- [ ]', '- [x]', 1) if (m := re.match(r'- \[ \] `([^`]+)`', l)) and not gone & set(
        n for i, _, al in parse(a.batch) if i == m[1] for n in [i, *al]) else l for l in mid.split('\n'))
    if not gone:
        before = before.replace(f'| {a.batch} |', f'| {a.batch} (done) |')
    with open(LIST, 'w', encoding='utf-8') as f:
        f.write(before + mid + after)
    print(f'{mid.count("- [x]")} lines ticked, {mid.count("- [ ]")} open')


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest='cmd', required=True)
    def add(name, *args):
        q = sub.add_parser(name)
        for flags, kw in args:
            q.add_argument(*flags, **kw)
        q.set_defaults(f=globals()['cmd_' + name])
    batch, out = (('batch',), {}), (('-o', '--output'), {'required': True})
    many = {'action': 'append', 'metavar': 'A=B'}
    add('show', batch)
    add('refs', batch, out)
    add('parts', (('words',), {'nargs': '+'}), out)
    add('sheet', (('dir',), {}), out)
    add('check', (('svg',), {'nargs': '+'}), (('--warnings',), {'action': 'store_true'}))
    add('render', batch, (('--svg-dir',), {'required': True}), (('--map',), many), (('--flat',), {'action': 'append', 'metavar': 'ICON[=SIZES]'}),
        (('--black',), {'action': 'store_true'}), (('--force',), {'action': 'store_true'}))
    add('link', batch, (('--to',), many), (('--skip',), {'action': 'append'}), (('-n', '--dry-run'), {'action': 'store_true'}))
    add('verify', batch, (('-o', '--output'), {}))
    add('done', batch, (('--force',), {'action': 'store_true'}))
    a = p.parse_args()
    for k in ('output', 'dir'):
        if getattr(a, k, None):
            setattr(a, k, os.path.abspath(getattr(a, k)))
    if getattr(a, 'svg', None):
        a.svg = [os.path.abspath(x) for x in a.svg]
    os.chdir(REPO)
    a.f(a)


if __name__ == '__main__':
    main()
