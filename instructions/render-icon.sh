#!/usr/bin/env bash
# Written with AI assistance (Claude Code, Claude Opus 5.5 / claude-opus-5-5); see AI-DISCLOSURE.md.
# Render the ten final, shadowed PNGs of one icon with the repository's
# krita-shadow.py, run headlessly through Krita's `kritarunner`.
#
# Usage (from anywhere):
#   instructions/render-icon.sh [--black] [--no-shadow-at SIZES] [--no-shadow] [--out DIR] SVG_NAME ICON_NAME
#
#   SVG_NAME   path under icons-svg/ without .svg       e.g. actions/zoom/zoom-original
#   ICON_NAME  <context>/<icon-name> without .png       e.g. actions/zoom-original
#   --black    use shadow.<S>.asl (#000000) instead of the default navy shadow-alt.<S>.asl
#   --no-shadow-at SIZES  leave the shadow out at these sizes only, e.g. 16,22,24,32,
#              where it would blur the icon (icon-generation.md section 7.3)
#   --no-shadow  no shadow at any size: icons of only simple lines or plain
#              letters (section 7.3 A), or when a human asks for it
#   Objects with class="no-shadow" in the SVG get no shadow; the others do (7.3 A).
#   --out DIR  write <S>x<S>/<context>/<name>.png under DIR instead of the theme tree
#              (use a scratch dir for previews)
#
# Finding Krita, in order:
#   1. $KRITA_APPIMAGE (path to a Krita AppImage)
#   2. `kritarunner` on PATH (distribution package)
#   3. a krita-*-x86_64.AppImage at most two levels below $HOME
#   4. otherwise a pinned Krita AppImage (~365 MB) is downloaded from
#      download.kde.org into a temporary directory and deleted on exit.
#      Set KRITA_NO_DOWNLOAD=1 to fail instead.
set -euo pipefail

KRITA_VERSION=5.3.5
KRITA_URL="https://download.kde.org/stable/krita/${KRITA_VERSION}/krita-${KRITA_VERSION}-x86_64.AppImage"

REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
ALT=true
NO_SHADOW=false
NO_SHADOW_AT=""
SIZES="512 256 128 96 64 48 32 24 22 16"
OUT="$REPO/home/dot-local/icons/Luna"

while [[ $# -gt 0 ]]; do
  case "$1" in
    --black) ALT=false; shift ;;
    --no-shadow) NO_SHADOW=true; shift ;;
    --no-shadow-at)
      NO_SHADOW_AT="${2:-}"; shift; shift || true
      for s in ${NO_SHADOW_AT//,/ }; do
        [[ " $SIZES " == *" $s "* ]] || { echo "--no-shadow-at: not an icon size: $s" >&2; exit 2; }
      done
      [[ -n "$NO_SHADOW_AT" ]] || { echo "--no-shadow-at needs sizes" >&2; exit 2; } ;;
    --out) OUT="$(mkdir -p "$2" && cd "$2" && pwd)"; shift 2 ;;
    -h|--help) sed -n '2,26p' "$0"; exit 0 ;;
    -*) echo "unknown option $1" >&2; exit 2 ;;
    *) break ;;
  esac
done
[[ $# -eq 2 ]] || { sed -n '2,26p' "$0" >&2; exit 2; }
SVG_NAME="${1%.svg}"
ICON_NAME="${2%.png}"
[[ -f "$REPO/icons-svg/$SVG_NAME.svg" ]] || { echo "no such master: icons-svg/$SVG_NAME.svg" >&2; exit 1; }
command -v inkscape >/dev/null || { echo "inkscape is required" >&2; exit 1; }

TMP="$(mktemp -d)"
MOUNT_PID=""
cleanup() {
  [[ -n "$MOUNT_PID" ]] && kill "$MOUNT_PID" 2>/dev/null && wait "$MOUNT_PID" 2>/dev/null || true
  rm -rf "$TMP"
}
trap cleanup EXIT

run_args=()
appimage="${KRITA_APPIMAGE:-}"
if [[ -z "$appimage" ]] && command -v kritarunner >/dev/null; then
  run_args=(kritarunner)
else
  if [[ -z "$appimage" ]]; then
    appimage="$(find "$HOME" -maxdepth 2 -name 'krita-*-x86_64.AppImage' -type f 2>/dev/null | sort -V | tail -1 || true)"
  fi
  if [[ -z "$appimage" ]]; then
    [[ "${KRITA_NO_DOWNLOAD:-}" == 1 ]] && { echo "Krita not found and KRITA_NO_DOWNLOAD=1" >&2; exit 1; }
    echo "Krita not found; downloading $KRITA_URL to a temporary directory (deleted afterwards)" >&2
    appimage="$TMP/krita.AppImage"
    curl -fL --proto '=https' --progress-bar -o "$appimage" "$KRITA_URL"
  fi
  chmod +x "$appimage" 2>/dev/null || true
  # Mount the AppImage (stays mounted while this process lives).
  "$appimage" --appimage-mount > "$TMP/mount.txt" 2>/dev/null &
  MOUNT_PID=$!
  for _ in $(seq 1 60); do [[ -s "$TMP/mount.txt" ]] && break; sleep 0.5; done
  M="$(head -1 "$TMP/mount.txt")"
  [[ -x "$M/usr/bin/kritarunner" ]] || { echo "could not mount $appimage" >&2; exit 1; }
  pylibs="$M/usr/lib/krita-python-libs"
  run_args=(env "PYTHONDONTWRITEBYTECODE=1" "PYTHONHOME=$M/usr" "LD_LIBRARY_PATH=$M/usr/lib" "QT_PLUGIN_PATH=$M/usr/plugins"
            "PYTHONPATH=$REPO/instructions:$pylibs" "$M/usr/bin/kritarunner")
fi

# krita SVG_BASE SVG_NAME ICON_NAME NO_SHADOW NO_SHADOW_AT OUT: one run of krita-shadow.py
krita() {
  local args log="$TMP/krita.log" failed=0 s f
  args=$(printf '{"svgBasePath": "%s", "svgFileName": "%s", "outFileName": "%s", "altShadow": %s, "noShadow": %s, "noShadowSizes": [%s], "outBasePath": "%s"}' \
    "$1" "$2" "$3" "$ALT" "$4" "$5" "$6")
  touch "$TMP/start"
  KRITA_SHADOW_ARGS="$args" PYTHONDONTWRITEBYTECODE=1 PYTHONPATH="$REPO/instructions${PYTHONPATH:+:$PYTHONPATH}" \
    "${run_args[@]}" -s krita_shadow_runner >"$log" 2>&1 || true

  # Krita doesn't forward Python's stdout, so judge success by the absence of a
  # traceback and by all ten PNGs having been (re)written during this run.
  if grep -q 'Traceback' "$log"; then
    grep 'krita.scripting' "$log" | tail -20 >&2
    failed=1
  fi
  for s in $SIZES; do
    f="$6/${s}x${s}/$3.png"
    [[ "$f" -nt "$TMP/start" ]] || { echo "not written: $f" >&2; failed=1; }
  done
  if [[ $failed == 1 ]]; then
    cp "$log" "${TMPDIR:-/tmp}/krita-render-last.log"
    echo "render FAILED; Krita log: ${TMPDIR:-/tmp}/krita-render-last.log" >&2
    exit 1
  fi
}

# Objects marked class="no-shadow" (section 7.3): the solid and the marked
# objects are rendered as separate layers before anything in the theme changes.
kinds="" with_shadow=""
for s in $SIZES; do
  [[ ",$NO_SHADOW_AT," == *",$s,"* ]] || with_shadow+=" $s"
done
if [[ $NO_SHADOW == false && -n "$with_shadow" ]]; then
  kinds="$(python3 "$REPO/instructions/shadow_layers.py" split "$REPO/icons-svg/$SVG_NAME.svg" "$TMP/svg" $with_shadow)"
  [[ "$kinds" != flat ]] || NO_SHADOW=true
fi

echo "Rendering icons-svg/$SVG_NAME.svg -> $OUT/<S>x<S>/$ICON_NAME.png (shadow: $([[ $NO_SHADOW == true ]] && echo none || ([[ $ALT == true ]] && echo navy || echo black))${NO_SHADOW_AT:+, none at $NO_SHADOW_AT}${kinds:+, layers: $kinds})" >&2
if [[ $NO_SHADOW == false && -n "$kinds" ]]; then
  n=0
  for kind in $kinds; do
    krita "$TMP/svg" "$n" "$ICON_NAME" "$([[ $kind == flat ]] && echo true || echo false)" "$NO_SHADOW_AT" "$TMP/layers/$n"
    n=$((n + 1))
  done
fi
krita "$REPO/icons-svg" "$SVG_NAME" "$ICON_NAME" "$NO_SHADOW" "$NO_SHADOW_AT" "$OUT"
if [[ $NO_SHADOW == false && -n "$kinds" ]]; then
  # shellcheck disable=SC2086
  python3 "$REPO/instructions/shadow_layers.py" merge "$TMP/layers" "$ICON_NAME" "$OUT" $with_shadow
fi

# Krita saves a "<file>.png~" backup next to every PNG it overwrites; drop
# the ones this run created so they never end up in the theme or a commit.
for s in $SIZES; do
  b="$OUT/${s}x${s}/$ICON_NAME.png~"
  [[ -f "$b" && "$b" -nt "$TMP/start" ]] && rm -f -- "$b"
done
echo "done: 10 PNGs written" >&2
