# Remove a generated icon: procedure

> Written with AI assistance (Claude Code, Claude Opus 5.5 / claude-opus-5-5); see AI-DISCLOSURE.md.

This is the step-by-step procedure for removing an icon, usually an
AI-generated experiment, from the theme. Rules referenced here are in
[icon-generation.md](icon-generation.md). To make an icon, follow
[create-icon.md](create-icon.md).

An icon lives in many places: an SVG master and its `.<S>.svg` variants
in `icons-svg/`, ten PNGs in `home/dot-local/icons/Luna/<S>x<S>/<context>/`,
alias symlinks in any size or context pointing at those PNGs, and
disclosure records. Removing only some of them breaks the theme with
missing sizes or dangling links, or leaves the disclosure wrong. Follow
every step.

`instructions/remove-icon.sh` finds all the files. It is a **dry run
unless given `--delete`**.

## 1. Identify the icon

You need two names, which usually differ:

- **SVG name**: the path under `icons-svg/` without `.svg`, e.g.
  `status/example/example-icon`.
- **Icon name**: `<context>/<icon-name>` without `.png`, e.g.
  `status/example-icon`.

Find both in the icon's entries in `instructions/ai-icon-log.md` (its
**SVG** and **PNGs** fields). Read **every** entry that mentions the icon,
including later modifications and corrections.

- **Not in the log?** Then it isn't a logged AI-generated icon. It is
  probably hand-made by the maintainer. Stop and ask the user to confirm
  explicitly that they want to remove that icon before you go on.
- **Is another icon based on it?** Check the log's **Based on** fields and
  `grep -rn <name> icons-svg`. Removing it doesn't break those icons, but
  tell the user.

## 2. Dry run and confirm

```bash
instructions/remove-icon.sh <svg-name> <context>/<icon-name>
```

Use `-` for a part that doesn't exist, e.g. PNGs only:
`instructions/remove-icon.sh - status/example-icon`.

Show the user the list it prints. If the user's request already named
exactly this icon **and** the list holds no surprises (no aliases, no
committed files, nothing hand-made), that request is the go-ahead.
Otherwise get a clear yes **before** deleting. Point out:

- **Alias symlinks** in the list, e.g. `apps/foo.png -> ../status/x.png`.
  Those icon names will disappear from the theme too. If the user wants to
  keep an alias name working, re-point it at another icon instead (see
  icon-generation.md section 8). Never leave it dangling.
- **Untracked files** (never committed) can't be restored from git. The
  script moves them to the desktop trash (`gio trash`), not a permanent
  delete. Say so.
- **Missing PNG sizes**, if the script reports any.

## 3. Delete

```bash
instructions/remove-icon.sh --delete <svg-name> <context>/<icon-name>
```

Tracked files go through `git rm`, so they are recoverable from history.
Untracked files go to the trash. If `gio` isn't available, the script
refuses to delete untracked files. Then stop and tell the user. Don't fall
back to `rm`.

## 4. Verify

```bash
instructions/remove-icon.sh <svg-name> <context>/<icon-name>   # must say "nothing found"
find home/dot-local/icons/Luna -xtype l                          # must print nothing
git status --short
```

`git status` must show only the intended deletions plus your edits from
step 5.

## 5. Update the records

The dry run tells you which case applies.

### 5a. Never committed (`NEVER COMMITTED`)

None of the icon's files was ever in git history, so the icon was an
**experiment**. The log and disclosures record what actually lands in the
repository, not every attempt. Keeping discarded experiments out keeps
them clean. **Treat it as never created**:

1. **Remove the icon's entries** from `instructions/ai-icon-log.md`. Don't
   add a "deleted" entry. If an entry also covers other icons (e.g. one
   correction entry for two icons), edit it to drop only this icon and
   keep the rest.
2. **Remove its mentions** from `AI-DISCLOSURE.md` (Icons row) and the
   `README.md` "AI usage" section. If no AI-made icons remain, put the
   wording back to "none".
3. If the dry run says the **committed** log already mentions the icon,
   do this anyway, but say so in your report. History still holds the
   old entry.

This is the only case in which log entries or disclosures may be
removed.

### 5b. Committed (`COMMITTED`)

The icon was part of the repo's history, so its record stays:

1. **Log entry** in `instructions/ai-icon-log.md`: add a new entry at the
   top using the template, with the action **deleted**. List every
   removed file and alias, why it was removed, and who asked. The
   **Agent** field names your tool and exact model. Don't edit or delete
   the icon's earlier entries.
2. **`AI-DISCLOSURE.md`**: in the Icons row of the summary, mark the icon
   as removed with the date, e.g.
   ``~~`status/example-icon`~~ (removed YYYY-MM-DD)``. Keep the tool and
   model information.
3. **`README.md` "AI usage"** section: if it names the icon, update the
   sentence the same way.

### Either case

Review the "Other mentions" the script printed and fix any remaining
references, e.g. examples in docs that point at the removed icon.

## 6. Report

Tell the user which files and aliases were removed (and where untracked
files went), whether the icon was never committed (5a) or committed (5b),
the verification result, and the log and disclosure updates.
Don't commit unless asked. If asked to commit, end the message with an AI
trailer naming the tool and model (see `AI-DISCLOSURE.md`).
