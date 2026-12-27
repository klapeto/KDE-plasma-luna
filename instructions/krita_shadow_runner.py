"""Run the repository's krita-shadow.py headlessly through Krita's `kritarunner`.

krita-shadow.py is the only supported way to produce final icon shadows. It is
written for Krita's Scripter (hard-coded paths, globals at the top). This
wrapper runs that exact script unchanged, only overriding its top-level
settings, so agents can render without the Krita GUI.

Written with AI assistance (Claude Code, Claude Opus 5.5 / claude-opus-5-5); see AI-DISCLOSURE.md.

Usage (see instructions/icon-generation.md, section 7):

    KRITA_SHADOW_ARGS='{"svgFileName": "actions/zoom/zoom-original",
                        "outFileName": "actions/zoom-original",
                        "altShadow": true}' \
    PYTHONPATH=<repo>/instructions \
    kritarunner -s krita_shadow_runner

Optional keys: "noShadow" (default false), "noShadowSizes" (list of sizes
that get no shadow, default none), "outBasePath" (default: the theme
tree; point it at a scratch copy for previews), "svgBasePath" (default:
<repo>/icons-svg; the layers of shadow_layers.py use it), "repo" (default: this
file's repository).
"""
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)


class _NoShadowAt:
    """Stands in for the script's `noShadow`: true while its loop is at one of `sizes`."""

    def __init__(self, sizes, scope):
        self.sizes, self.scope = sizes, scope

    def __bool__(self):
        return self.scope["x"] in self.sizes

    def __repr__(self):  # how the override below writes it into the script
        return "_no_shadow_at"


def _settings():
    raw = os.environ.get("KRITA_SHADOW_ARGS")
    if not raw:
        raise SystemExit("KRITA_SHADOW_ARGS is not set (JSON with svgFileName, outFileName, altShadow)")
    cfg = json.loads(raw)
    for key in ("svgFileName", "outFileName", "altShadow"):
        if key not in cfg:
            raise SystemExit(f"KRITA_SHADOW_ARGS is missing '{key}'")
    repo = os.path.abspath(cfg.get("repo", REPO))
    return {
        "svgFileName": cfg["svgFileName"],
        "outFileName": cfg["outFileName"],
        "altShadow": bool(cfg["altShadow"]),
        "noShadow": bool(cfg.get("noShadow", False)),
        "svgBasePath": os.path.abspath(cfg.get("svgBasePath", os.path.join(repo, "icons-svg"))) + "/",
        "outBasePath": os.path.abspath(cfg.get("outBasePath", os.path.join(repo, "home/dot-local/icons/Luna"))) + "/",
        "styleBasePath": os.path.join(repo, "shadow-styles") + "/",
    }


def __main__(args):
    from krita import Krita

    cfg = _settings()
    # Krita (esp. the AppImage) runs with its own library/Python/Qt paths.
    # They are already loaded; drop them so the script's `inkscape`
    # subprocess uses the system libraries instead of crashing.
    for var in ("LD_LIBRARY_PATH", "PYTHONHOME", "PYTHONPATH", "QT_PLUGIN_PATH", "APPDIR", "APPIMAGE"):
        os.environ.pop(var, None)
    script_path = os.path.join(REPO, "krita-shadow.py")
    source = open(script_path, encoding="utf-8").read()
    scope = {"__name__": "krita_shadow", "Krita": Krita}
    sizes = json.loads(os.environ["KRITA_SHADOW_ARGS"]).get("noShadowSizes") or []
    if sizes and not cfg["noShadow"]:
        cfg["noShadow"] = scope["_no_shadow_at"] = _NoShadowAt(set(sizes), scope)
    # Override the script's top-level assignments; everything else runs as is.
    for name, value in cfg.items():
        source, n = re.subn(rf"^{name}\s*=.*$", f"{name} = {value!r}", source, count=1, flags=re.M)
        if n != 1:
            raise SystemExit(f"krita-shadow.py no longer defines '{name}' at top level; update this wrapper")
    for size in (512, 256, 128, 96, 64, 48, 32, 24, 22, 16):
        os.makedirs(os.path.dirname(f"{cfg['outBasePath']}{size}x{size}/{cfg['outFileName']}"), exist_ok=True)
    exec(compile(source, script_path, "exec"), scope)
    print(f"krita-shadow.py finished: {cfg['outFileName']} -> {cfg['outBasePath']}")
