#!/usr/bin/env bash
# Written with AI assistance (Claude Code, Claude Opus 5.5 / claude-opus-5-5); see AI-DISCLOSURE.md.
# List, and optionally remove, every file that belongs to one icon.
#
# Usage (from anywhere):
#   instructions/remove-icon.sh [--delete] SVG_NAME ICON_NAME
#
#   SVG_NAME   path under icons-svg/ without .svg       e.g. status/weather/weather-clear
#   ICON_NAME  <context>/<icon-name> without .png       e.g. status/weather-clear
#              (use "-" for either one to skip that part)
#   --delete   actually remove the files. Without it, nothing is changed (dry run).
#
# Covers:
#   - the SVG master and all size variants  icons-svg/SVG_NAME.svg, SVG_NAME.<S>.svg
#   - the ten PNGs                          home/dot-local/icons/Luna/<S>x<S>/ICON_NAME.png
#   - alias symlinks in any size/context that resolve to one of those PNGs
#
# Removal: files tracked by git are removed with `git rm` (recoverable from
# history). Untracked files are moved to the desktop trash with `gio trash`
# (recoverable). If gio is unavailable, untracked files are left in place.
# It also lists, but never edits, mentions of the icon in other files
# (log, disclosure, README), and says whether the icon was ever committed:
# a never-committed icon is treated as never created (see the skill).
set -euo pipefail

REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
PNG_ROOT="home/dot-local/icons/Luna"
SIZES=(512 256 128 96 64 48 32 24 22 16)
DELETE=false

[[ "${1:-}" == "--delete" ]] && { DELETE=true; shift; }
[[ $# -eq 2 ]] || { sed -n '3,24p' "$0" >&2; exit 2; }
SVG_NAME="${1%.svg}"
ICON_NAME="${2%.png}"
cd "$REPO"

files=()   # regular files and symlinks to remove, repo-relative

if [[ "$SVG_NAME" != "-" ]]; then
  dir="icons-svg/$(dirname "$SVG_NAME")"
  base="$(basename "$SVG_NAME")"
  [[ -f "icons-svg/$SVG_NAME.svg" ]] && files+=("icons-svg/$SVG_NAME.svg")
  while IFS= read -r f; do files+=("$f"); done < <(
    find "$dir" -maxdepth 1 -type f -regextype posix-extended \
      -regex ".*/$(printf '%s' "$base" | sed 's/[.[\*^$()+?{|]/\\&/g')\.[0-9]+\.svg" 2>/dev/null | sort)
fi

pngs=()
if [[ "$ICON_NAME" != "-" ]]; then
  for s in "${SIZES[@]}"; do
    p="$PNG_ROOT/${s}x${s}/$ICON_NAME.png"
    if [[ -L "$p" ]]; then
      echo "note: $p is itself an alias -> $(readlink "$p"); it will be removed, its target kept" >&2
      files+=("$p")
    elif [[ -f "$p" ]]; then
      files+=("$p"); pngs+=("$(realpath "$p")")
    fi
    [[ -f "$p~" ]] && files+=("$p~")   # Krita backup left by rendering
  done
  # Alias symlinks anywhere in the theme that resolve to one of these PNGs.
  if [[ ${#pngs[@]} -gt 0 ]]; then
    while IFS= read -r -d '' l; do
      t="$(realpath -m "$l")"
      for p in "${pngs[@]}"; do [[ "$t" == "$p" ]] && { files+=("${l#./}"); break; }; done
    done < <(find "$PNG_ROOT" -type l -print0)
  fi
fi

if [[ ${#files[@]} -eq 0 ]]; then
  echo "nothing found for SVG '$SVG_NAME' / icon '$ICON_NAME'" >&2
  exit 1
fi

echo "Files belonging to this icon (${#files[@]}):"
for f in "${files[@]}"; do
  if git ls-files --error-unmatch -- "$f" >/dev/null 2>&1; then state="tracked"; else state="untracked"; fi
  kind="file"; [[ -L "$f" ]] && kind="alias -> $(readlink "$f")"
  printf '  %-9s %s  (%s)\n' "$state" "$f" "$kind"
done

# Was any of this ever committed? (Current index or any commit in history.)
ever=0
for f in "${files[@]}"; do
  if git ls-files --error-unmatch -- "$f" >/dev/null 2>&1 || [[ -n "$(git log --all --format=%h -1 -- "$f" 2>/dev/null)" ]]; then
    ever=$((ever + 1))
  fi
done
echo
if [[ $ever -eq 0 ]]; then
  echo "NEVER COMMITTED: none of these files is in git history. Treat the icon as never created:"
  echo "  remove its log entries and disclosure mentions instead of adding a 'deleted' entry."
  logged="$(git show HEAD:instructions/ai-icon-log.md 2>/dev/null | grep -cF -- "$ICON_NAME" || true)"
  [[ "${logged:-0}" -gt 0 ]] && echo "  Note: the committed ai-icon-log.md already mentions $ICON_NAME ($logged line(s)); say so in the report."
else
  echo "COMMITTED: $ever of ${#files[@]} file(s) are in git history. Keep the log entries and add a 'deleted' entry."
fi

missing=()
if [[ "$ICON_NAME" != "-" ]]; then
  for s in "${SIZES[@]}"; do [[ -e "$PNG_ROOT/${s}x${s}/$ICON_NAME.png" ]] || missing+=("${s}x${s}"); done
  [[ ${#missing[@]} -gt 0 ]] && echo "PNG sizes not present: ${missing[*]}"
fi

echo
echo "Other mentions (review by hand; not changed by this script):"
needle_svg="$(basename "$SVG_NAME")"; needle_icon="$(basename "$ICON_NAME")"
grep -rnF --exclude-dir=.git --exclude-dir=icons-svg --exclude-dir=home \
  -e "$ICON_NAME" -e "$needle_icon" ${SVG_NAME:+-e "$needle_svg"} . 2>/dev/null \
  | grep -v '^./instructions/remove-icon.sh' | cut -c1-160 || echo "  none"

if ! $DELETE; then
  echo
  echo "Dry run: nothing was changed. Re-run with --delete to remove the files above."
  exit 0
fi

echo
have_gio=false; command -v gio >/dev/null && have_gio=true
kept=()
for f in "${files[@]}"; do
  if git ls-files --error-unmatch -- "$f" >/dev/null 2>&1; then
    if git rm -q -- "$f"; then echo "git rm   $f"; else kept+=("$f"); fi
  elif $have_gio && gio trash -- "$f" 2>/dev/null; then
    echo "trashed  $f"
  else
    kept+=("$f")
  fi
done
# Remove directories under icons-svg/ that became empty.
[[ "$SVG_NAME" != "-" ]] && find "icons-svg/$(dirname "$SVG_NAME")" -depth -type d -empty -delete 2>/dev/null || true

if [[ ${#kept[@]} -gt 0 ]]; then
  echo "FAILED: these files were NOT removed (git rm failed, or gio trash unavailable/unsupported" >&2
  echo "on this filesystem; untracked files are never deleted permanently by this script):" >&2
  printf '  %s\n' "${kept[@]}" >&2
  echo "Ask the human how to dispose of them (e.g. move them to a backup folder)." >&2
  exit 1
fi

# Dangling symlinks left behind would break the theme.
dangling="$(find "$PNG_ROOT" -xtype l 2>/dev/null | wc -l)"
echo "done. Dangling symlinks in the theme now: $dangling"
