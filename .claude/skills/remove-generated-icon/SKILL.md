---
name: remove-generated-icon
description: Remove an icon, typically an AI-generated experiment, from the Luna icon theme completely and safely. This covers the SVG master and size variants, all ten PNGs, the alias symlinks pointing at them, the icon log and the AI disclosure. Use when asked to remove, delete, drop, discard or undo a generated or AI-made icon (e.g. "remove the icon we just made").
---

<!-- Written with AI assistance (Claude Code, Claude Opus 5.5 / claude-opus-5-5); see AI-DISCLOSURE.md. -->

# Remove a generated icon

Read [instructions/remove-icon.md](../../../instructions/remove-icon.md)
in full and follow it step by step. That file is the single source of the
procedure, shared with agents that don't use Claude Code skills, so don't
work from memory or from this summary.

In short, it:

1. identifies the SVG and icon names from `instructions/ai-icon-log.md`;
2. runs `instructions/remove-icon.sh` as a dry run, then with `--delete`;
3. verifies nothing is left;
4. updates the records. A never-committed icon (an experiment) is treated
   as never created. A committed icon gets a "deleted" log entry.

Ask the user first whenever the dry run shows aliases, committed files or
an icon that isn't in the log. Name your exact model in every record you
write.
