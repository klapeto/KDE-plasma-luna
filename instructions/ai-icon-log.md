# AI icon log

> Template written with AI assistance (Claude Code, Claude Opus 5.5 / claude-opus-5-5); see [AI-DISCLOSURE.md](../AI-DISCLOSURE.md).

Every icon that an AI agent creates, modifies, re-renders, aliases, renames or
deletes is recorded here, **one entry per task, newest first**. This file is
append-only. Never edit or remove earlier entries. If an earlier entry was
wrong, add a new entry that corrects it. **One exception:** when an icon
that was never committed is removed, its entries are removed too, as if
it had never been created (see [remove-icon.md](remove-icon.md)).

The full requirements are in
[icon-generation.md, section 11](icon-generation.md#11-log-the-change-in-ai-icon-logmd).

## Entry template

Copy this block to the top of the "Entries" section below and fill it in.
Write "none" rather than deleting a line.

```markdown
### YYYY-MM-DD — <context>/<icon-name>[, …] — <new | modified | re-rendered | alias | renamed | deleted>

- **Agent:** <tool> / <exact model name and ID, e.g. Claude Code / Claude Opus 5.5 (claude-opus-5-5); "local model" is not enough>
- **Requested by / request:** <who asked, and a one-line summary of the request>
- **Concept:** <metaphor, objects (≤3), perspective, and why; each object's defining shape features and colours>
- **Based on:** <existing SVGs or parts reused, or "drawn from scratch"; for a reference, what was kept and what was changed to make it Luna style>
- **SVG:** <icons-svg/… paths created or changed, incl. .<S>.svg variants and why each exists>
- **PNGs:** <icon names rendered (10 sizes each)> · shadow <navy | black | none> · Krita <found at … | temporarily downloaded <version>>
- **Aliases:** <alias.png -> target.png, …, or none>
- **Verification:** <check-icon.py result: errors/warnings, and how the warnings were judged; review sheet (preview-icon.py): one line each for the silhouette, look-alike, 16 px, colour and style tests, with counts (bumps, rays, proportions) and what each object reads as. "Reads fine" or "Yes" alone is not enough>
- **Deviations:** <every deviation from icon-generation.md and why, or none>
- **Open issues:** <anything left for a human, or none>
```

## Entries

<!-- New entries go directly below this line, newest first. -->
