# AI usage disclosure

This repository is a hand-made KDE Plasma theme. Some parts of it were
written or generated with AI tools. This file lists **every** use of AI in
the repository and the rules that keep that list complete.

If something here is missing or wrong, that is a bug. Please open an issue.

## Summary

| Area | AI involvement |
|---|---|
| Plasma theme, Aurorae, Kvantum, colour scheme, look-and-feel, plasmoids | None |
| Icons (`icons-svg/`, `home/dot-local/icons/Luna/`) | Human-made, except the `status/user-*` status icons (`user-online`, `user-away`, `user-busy`, `user-idle`, `user-invisible`, `user-offline`, `user-not-tracked-symbolic`), 112 `status/network-*` icons (mobile technology, locked, limited, off, Bluetooth and wired states; listed in the log), 69 `battery-*` icons (power-profile combinations, `battery-profile-performance`, `battery-profile-balanced`, `battery-ups`), 134 further `status` icons (listed in the log), 153 `applets` icons (`weather-*`, `osd-*`, the Plasma applets and user pictures of batch D19 and the window effects of batch D20; listed in the log) and `applets/weather-clouds-wind.16`, 44 further `devices` icons (audio, camera, drive, optical media, key, phone, socket and other devices; listed in the log), 69 `preferences` icons (server, web browser, window, desktop, virtualisation and other settings; listed in the log; about 20 of them are the maintainer's own masters rescaled without their baked-in shadows), 54 `places` icons (11 coloured folders, 40 folders holding an object, mail inbox and outbox trays, the KDE neon logo; listed in the log) and `categories/applications-education-science`, 28 `actions/mail-*` icons (envelope with a badge; listed in the log), 34 navigation and view-control `actions` icons (`go-*`, `page-*`, `pan-*`, `sidebar-*`, handles and overflow menus; listed in the log), 33 view and zoom `actions` icons (`view-*`, `zoom-*`, `zone-*`; listed in the log), 45 document, folder, list and tag `actions` icons (`document-*`, `folder-*`, `dialog-*`, `quickopen-*` and others; listed in the log), 53 media and audio `actions` icons (`media-*`, `filename-*`, `minuet-*`, `smiley-*` and others; listed in the log), 52 text formatting `actions` icons (`format-*`, `text-*`, `font-*` and others; listed in the log), 50 editing and inserting `actions` icons (`edit-*`, `insert-*`, `xml-*` and others; listed in the log), 52 window, session and system `actions` icons (`window-*`, `system-*`, `help-donate-*` and others; listed in the log), 37 calendar and PIM `actions` icons (`view-calendar-*`, `view-time-schedule-*` and others; listed in the log), the certificate and barcode `actions` icons (`view-certificate-*`, `view-barcode*`; batch D21), 48 finance `actions` icons (`view-financial-*`, `view-institution*`, `skrooge_*` and others; batch D22), 27 version control and debugging `actions` icons (`vcs-*`, `debug-*` and others; batch D23), 26 flag, game and messaging `actions` icons (`flag-*`, `games-*`, `im-*`, `irc-*` and others; batch D24), 28 table and border `actions` icons (`format-border-*`, `gnumeric-*` and others; batch D25), 25 more table `actions` icons (`gnumeric-*`, `mergecell*` and others; batch D26), 49 chart `actions` icons (`labplot-*`, `office-chart-*` and others; batch D27), 37 drawing `actions` icons (`draw-*` and others; batch D28), 36 layer and paint `actions` icons (`layer-*`, `paint-*`, `stroke-*` and others; batch D29), 33 node and object `actions` icons (`format-*-node`, `node-*`, `object-*` and others; batch D30), 35 path and object `actions` icons (`path-*`, `object-*`, `selection-*` and others; batch D31), 36 distribution and snapping `actions` icons (`distribute-*`, `escape-direction-*`, `snap-*` and others; batch D32), 33 snapping and transformation `actions` icons (`snap-*`, `transform-*`, `trim-*`; batch D33), 33 photo and image effect `actions` icons (`preview-*`, `depth*`, `pixelate` and others; batch D34), 29 Kdenlive and timeline `actions` icons (`kdenlive-*`, `keyframe-*`, `timeline-*`; batch D35), 47 astronomy, map, physics and Krusader `actions` icons (`kstars_*`, `map-*`, `step_object_*`, `kr_*` and others; batch D36), 29 other `actions` icons (UML shapes, `mode*`, `error*`, `formula` and others; batch D37), 26 more `actions` icons (`next*`, `prev*`, `warn*`, `texlion` and others; batch D38), 32 `emotes` icons (batch D39, which also added the `emotes` folders to `index.theme` and `index_workaround.theme`), 146 file type icons (`mimetypes/`, batches D11 to D14; listed in the log), 152 application icons (`apps/`, batches D15 to D18; listed in the log), `apps/discord` and `apps/claude-desktop` (app logos redrawn in Luna style), 20 code editor `actions` icons (`find-forward`, `find-backward`, `group-by-*`, `bulb-*`, `clipboard-diff`, `match-case` and others), 29 `status` icons (`process-*`, `camera-video-off`, `level-*`, `shield`, `security-info`, `security-unknown`), 850 more `actions` icons (`window-pane-*`, `window-popup-*`, `profile*`, `radar`, `rerun`, `bug-disabled`, `method-*` and others), `places/folder-module`, `places/folder-annotation`, `places/folder-edit`, `places/folder-green-build`, `places/folder-orange-module`, `places/folder-globe-remove`, `places/folder-blue-build`, `places/folder-orange-build`, `places/folder-extracted`, `places/folder-test`, `places/folder-function`, `places/folder-server`, `places/folder-scroll`, `places/folder-assembly`, `places/folder-run`, `places/folder-filter`, `places/folder-diff`, `places/folder-link`, `places/folder-package-diff`, `places/folder-package-off`, `places/folder-tar-diff`, `places/folder-tar-off`, `places/folder-tools`, `places/folder-wand`, `places/folder-variable`, `places/folder-shader`, `places/folder-game`, `mimetypes/file-locked`, `mimetypes/file-ignored`, `mimetypes/file-user`, `mimetypes/http-file`, `mimetypes/interface-file`, `mimetypes/java-web-file`, `mimetypes/json-schema`, `mimetypes/profile-file`, `mimetypes/regex-file`, `mimetypes/assembly-file`, `mimetypes/outline-file`, `mimetypes/script-test`, `mimetypes/script-plug`, `mimetypes/document-table`, `mimetypes/json-key`, `mimetypes/schema-link`, `mimetypes/document-camera`, `mimetypes/mustache-file`, `mimetypes/xslt-file`, `mimetypes/xpath-file`, `mimetypes/schema-add`, `mimetypes/fs-source-file`, `mimetypes/fs-script-file`, `mimetypes/fs-signature-file`, `mimetypes/assembly-file-link`, `mimetypes/event-file`, `mimetypes/binary-bug`, `mimetypes/cs-script-file`, `mimetypes/assembly-file-add`, `mimetypes/assembly-file-error`, `mimetypes/assembly-file-search`, `mimetypes/assembly-file-diff`, `mimetypes/library-add`, `mimetypes/document-tag`, `mimetypes/document-window`, `mimetypes/vb-source-file`, `mimetypes/fs-project-file`, `mimetypes/vb-project-file`, `mimetypes/cs-project-file-clock`, `mimetypes/fs-project-file-clock`, `mimetypes/vb-project-file-clock`, `mimetypes/library-warning`, `mimetypes/library-lock`, `mimetypes/document-scope`, `mimetypes/document-placeholder`, `mimetypes/document-wand`, `mimetypes/document-compass`, `mimetypes/project-software`, `mimetypes/document-shortcut`, `mimetypes/js-source-file`, `mimetypes/ts-source-file`, `mimetypes/shader-file`, `mimetypes/library-remove`, `mimetypes/archive-wheel`, `mimetypes/document-wheel`, `mimetypes/document-plugin`, `places/folder-wheel`, `devices/server-disc`, `devices/server-go`, `status/shield-link`, `status/virtual-machines-stopped`, `mimetypes/json-wheel`, `mimetypes/json-wheel-blue`, `mimetypes/list-wheel`, `devices/server-clock`, `devices/server-warning`, `devices/server-go-off`, `devices/hard-disk-claim`, `devices/hard-disk-gear`, `status/shield-user`, `mimetypes/cmake-bug`, `mimetypes/cmake-refresh`, `mimetypes/makefile-refresh`, `devices/computer-bug`, `devices/cpu-refresh`, 4 `devices/game-controller-*`, `mimetypes/json-package`, `mimetypes/ts-source-file-gear`, `mimetypes/ts-source-file-gear-off`, `mimetypes/list-package`, `mimetypes/document-clock`, `mimetypes/list-wand`, `mimetypes/go-module`, `mimetypes/go-lock`, `mimetypes/go-workspace`, `mimetypes/rust-refresh`, `mimetypes/xml-java`, `mimetypes/xml-bean`, `mimetypes/changelog-add`, `mimetypes/changelog-move`, `mimetypes/changelog-star`, `places/folder-python`, `places/folder-refresh`, `status/shield-cancel`, `status/shield-red-hourglass`, `status/shield-green-hourglass`, `status/shield-refresh`, `devices/monitor-server`, `devices/server-monitor`, `places/folder-axes`, `places/folder-cube`, `places/folder-event`, `places/folder-plugin`, `mimetypes/document-android`, `devices/smartwatch`, `devices/cellphone-run`, `devices/cellphone-search`, `devices/cellphone-link`, `devices/tablet-cellphone`, `devices/smartwatch-list`, `devices/smartwatch-dots`, `devices/input-touchscreen-add`, `devices/cellphone-landscape`, `devices/cellphone-landscape-reverse`, `devices/cellphone-portrait-reverse`, `devices/car-run`, `devices/monitors`, `devices/rotary-controller`, `devices/dram-down`, `devices/dram-raindrop`, `devices/dram-cup`, `status/level-empty`, `devices/cellphone-refresh`, `devices/cellphone-gear`, `devices/laptop-resize`, `devices/cellphone-resize`, `devices/tablet-resize`, `devices/foldable-resize`, `devices/smartwatch-1`, `devices/smartwatch-2`, `devices/smartwatch-hand`, `devices/smartwatch-rotate`, `devices/glasses-hand`, `devices/glasses-camera`, `devices/car-monitor`, `devices/laptop-monitor`, `devices/video-television-monitor`, `devices/smartwatch-monitor`, `devices/glasses-monitor`, `devices/vr-headset`, `devices/vr-headset-monitor`, `devices/laptop-cloud`, `devices/foldable-half-folded`, `devices/foldable-flipped`, `devices/foldable-dual-display`, `devices/foldable-rear-display`, `devices/foldable-tent`, `devices/car-cloud`, `devices/cellphone-cloud`, `devices/video-television-cloud`, `devices/smartwatch-cloud`, `devices/auth-sim-globe`, `devices/glasses`, `mimetypes/document-cube`, `devices/cpu-bug`, `devices/cellphone-android`, `devices/cellphone-off`, `devices/monitor-cellphone`, `devices/camera-photo-cancel`, `devices/camera-photo-check`, `devices/camera-photo-hourglass`, `devices/camera-photo-question`, `devices/camera-photo-star`, `devices/camera-photo-gear`, `devices/camera-photo-run`, `devices/camera-photo-pause`, `devices/dram-eye`, `mimetypes/text-refresh`, `mimetypes/script-function`, `mimetypes/document-star`, `mimetypes/document-error`, `mimetypes/document-warning`, `mimetypes/document-console`, `mimetypes/document-output`, `places/folder-orange-add` and `places/folder-project` made for intellij-luna-theme, the modified `status/network-mobile-0-edge` and `status/network-mobile-0-edge-locked`, and the re-rendered `actions/view-hidden`, `actions/view-visible` and `actions/draw-path` (48 px and up), made with Claude Code, Claude Opus 5.6 (`claude-opus-5-6`), reusing human-made Luna artwork except for the two app logos and about 15 objects and logos in the `places` icons (the weather icons also reuse `applets/weather-clouds-wind`, whose master was created with LM Studio Bionic, Muse Glimmer 1.5, `meta/muse-glimmer-1.5`, Q4_K). Every AI-made or AI-modified icon is listed, with tool and model, in [instructions/ai-icon-log.md](instructions/ai-icon-log.md). `actions/dblatex`, `places/folder-publicshare` and `actions/tab-new-background` were rebuilt from human-made Luna artwork (same tool and model). `icons-svg/actions/draw/blur.16.svg` was modified, and `status/network-mobile-0` to `-100` were re-rendered (same tool and model). In 210 human-made SVGs the built-in drop shadow was removed by AI (Claude Code, Claude Opus 5.6 / `claude-opus-5-6`); they carry the "modified" marker. In 84 human-made SVGs colours outside the Luna palette were replaced by AI (same tool and model), and the icons made from them were re-rendered. |
| Agent instructions and icon tooling | AI-written, directed and reviewed by the maintainer (see below). |
| `external-docs/` | Third-party reference material (Microsoft Learn, *Creating Windows XP Icons*). Not AI-authored. Copyright remains with its owner. |

> **Pending manual review:** the AI-made icons logged on 2026-12-25 (`user-*`, `view-hidden`/`view-visible`, `network-*`, `battery-*`, the other status icons, the `applets` icons, `discord` and `claude-desktop`, the `devices` icons, the `preferences` icons, the `places` icons and `applications-education-science`, the `actions/mail-*` icons, the `actions` icons of batches D03 to D10 and D21 to D39, the `mimetypes` icons of batches D11 to D14, the `apps` icons of batches D15 to D18) and the 1105 icons for intellij-luna-theme logged on 2026-12-27 and 2026-12-28 (batches D01 to D114 of that repository) have only been checked by the AI agent and its scripts. The maintainer (klapeto) still needs to review them by hand and edit whatever needs editing.

## AI-authored files

All of these were written by AI coding agents (Claude Code) at the
maintainer's request, then reviewed by the maintainer. "Not recorded" means
the work predates the rule that the model must be named, so the model is
unknown. It will not be guessed.

| File | Tool | Model | What the AI did |
|---|---|---|---|
| `AGENTS.md`, `CLAUDE.md` | Claude Code | Claude Opus 5.5 (`claude-opus-5-5`); batch entry: Claude Opus 5.6 (`claude-opus-5-6`) | Written by AI: entry point for AI agents. |
| `AI-DISCLOSURE.md` | Claude Code | Claude Opus 5.5 (`claude-opus-5-5`); icon lists and review note: Claude Opus 5.6 (`claude-opus-5-6`) | Written by AI: this file. |
| `instructions/icon-generation.md` | Claude Code | First version: not recorded. Rewrite and later revisions: Claude Opus 5.5 (`claude-opus-5-5`); batch script rows, shadow rules (5 rule 8, 7.3) and the page symbol rule (6.4): Claude Opus 5.6 (`claude-opus-5-6`) | Written by AI, then rewritten by AI after checking it against the repository's scripts, `.asl` styles and existing icons. |
| `instructions/windows-xp-icon-palette.gpl` | Claude Code | not recorded (disclosure comment added by Claude Opus 5.5 (`claude-opus-5-5`)) | Written by AI, transcribing Microsoft's published palette (Figure 6 of the guide). |
| `instructions/luna-icons.gpl` | Claude Code | Claude Opus 5.5 (`claude-opus-5-5`) | Written by AI: Inkscape palette combining the XP colours with neutrals and extras measured from the existing icons. The info and jacket blues were added at the maintainer's request with Claude Opus 5.6 (`claude-opus-5-6`). |
| `instructions/check-icon.py` | Claude Code | Claude Opus 5.5 (`claude-opus-5-5`) | Written by AI: icon verification script. |
| `instructions/preview-icon.py` | Claude Code | Claude Opus 5.5 (`claude-opus-5-5`) | Written by AI: review-sheet script (sizes, silhouettes, reference, siblings). |
| `instructions/shadow_layers.py` | Claude Code | Claude Opus 5.6 (`claude-opus-5-6`) | Written by AI: splits an SVG into layers with and without shadow for `render-icon.sh` and stacks the rendered PNGs. |
| `instructions/render-icon.sh`, `instructions/krita_shadow_runner.py` | Claude Code | Claude Opus 5.5 (`claude-opus-5-5`); `--no-shadow-at`, per-shape shadows and shadow notes: Claude Opus 5.6 (`claude-opus-5-6`) | Written by AI: headless wrapper around the maintainer's `krita-shadow.py`, which itself is unchanged and human-written. |
| `instructions/create-icon.md`, `instructions/remove-icon.md`, `instructions/remove-icon.sh` | Claude Code | Claude Opus 5.5 (`claude-opus-5-5`); shadow notes: Claude Opus 5.6 (`claude-opus-5-6`) | Written by AI: step-by-step procedures for creating and removing icons, and the removal helper script. |
| `.claude/skills/generate-icon/SKILL.md`, `.claude/skills/remove-generated-icon/SKILL.md` | Claude Code | Claude Opus 5.5 (`claude-opus-5-5`) | Written by AI: Claude Code skill wrappers that point to the two procedures. |
| `instructions/ai-icon-log.md` | Claude Code | Claude Opus 5.5 (`claude-opus-5-5`) (template) | Template written by AI. Each entry names the tool and model of the agent that wrote it. |
| `instructions/batch-icons.md`, `instructions/batch-icons.py`, `instructions/icon_parts.py` | Claude Code | Claude Opus 5.6 (`claude-opus-5-6`) | Written by AI: procedure and scripts for making one batch of missing icons (reference and review sheets, SVG composition from Luna parts, rendering, aliases, checks). |
| `instructions/missing-icons.md` | Claude Code | Claude Opus 5.6 (`claude-opus-5-6`) | Written by AI: batched work list of Breeze icon names missing from Luna, generated by comparing the two themes. |
| `instructions/svg-reorganisation.md` | Claude Code | Claude Opus 5.6 (`claude-opus-5-6`) | Written by AI: list of the SVG sources moved and renamed on 2026-12-26, checked by the maintainer. |
| `README.md` | Claude Code | Claude Opus 5.5 (`claude-opus-5-5`); icon lists and review note: Claude Opus 5.6 (`claude-opus-5-6`) | AI added the note pointing agents to `instructions/icon-generation.md` and the "AI usage" section. The rest is human-written. |

## Commits

| Commit | Note |
|---|---|
| `47a058f` "Initial AI instructions" | Contains the AI-authored files above. It was made before the trailer rule below existed, so it carries no AI trailer. Models: see the table above. |
| `091128f` "Disclose AI usage and require AI icon logging" | Trailer: `Co-Authored-By: Claude Opus 5.5`. |
| `5d101d1` "Size/pallete updates" | Contains AI-written changes to `instructions/` (Claude Code, Claude Opus 5.5) and an AI icon-log entry (LM Studio, Muse Glimmer 1.5). No AI trailer. |

From now on, AI involvement is visible in the commit itself (see the rules
below).

## Rules for all future AI use

These apply to every contributor and every AI tool, not only to icons.

0. **Always name the model.** Every disclosure below names both the
   **tool** (e.g. Claude Code) and the **exact model**: the product name
   and, where available, the model ID, e.g. `Claude Opus 5.5
   (claude-opus-5-5)`. If several models contributed, name each one. If
   the model is genuinely unknown, write "model not recorded". Never
   guess.
1. **Commit trailer.** Every commit that contains AI-written or
   AI-generated content ends with a trailer naming the tool and model, for
   example:

   ```text
   Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
   ```

   or, for other tools, `Assisted-by: <tool> (<model>)`.
2. **This file.** Any new AI-authored or substantially AI-modified file
   other than an icon is added to the table of AI-authored files, with
   tool and model, in the same change. When a different model later
   revises a listed file, add that model to its row. Icons are logged in `instructions/ai-icon-log.md` instead
   (rule 3).
3. **Icons.** Every AI icon creation, modification, re-render, alias,
   rename or deletion gets an entry in
   [instructions/ai-icon-log.md](instructions/ai-icon-log.md). Every SVG an
   AI creates or edits carries the marker comment described in
   [instructions/icon-generation.md](instructions/icon-generation.md)
   section 11.
4. **In-file marker.** AI-authored scripts and documents state it near
   the top, with the model, for example `Written with AI assistance
   (Claude Code, Claude Opus 5.5 / claude-opus-5-5); see AI-DISCLOSURE.md`.
5. **Pull requests** that include AI work say so in the description,
   naming the tool and model.
6. Never remove or soften an existing disclosure. **Exception:** an icon
   whose files were never committed and is then removed is treated as
   never created, so its log entries and mentions here are removed with
   it. Uncommitted icons are experiments. The disclosure covers what lands
   in the repository, and keeping discarded experiments out keeps it
   clean. (The removal procedure, `instructions/remove-icon.md`, checks this.) If a file is later
   fully rewritten by a human, add a note to the table rather than
   deleting the row.
