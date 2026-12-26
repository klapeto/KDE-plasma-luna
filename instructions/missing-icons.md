# Breeze icons missing from Luna

> Written with AI assistance (Claude Code, Claude Opus 5.6 / claude-opus-5-6); see AI-DISCLOSURE.md.

Work list for generating the rest of the theme in batches. It compares the icon
names in `/usr/share/icons/breeze/` with `home/dot-local/icons/Luna/` as of
2026-12-25 and does not update itself.

| | Icons to make | Names covered |
|---|---|---|
| New drawings (batches D01-D39) | 1542 | 3472 |
| Aliases to icons Luna already has (batches A01-A09) | 0 | 1321 |
| **Missing names in total** | **1542** | **4793** |
| Existing names without all ten sizes (list P) | 110 | 225 |

Missing names per Breeze context:

| Context | Names in Breeze | Missing in Luna |
|---|---|---|
| `actions` | 4354 | 3711 |
| `applets` | 233 | 109 |
| `apps` | 373 | 305 |
| `categories` | 36 | 19 |
| `devices` | 196 | 0 |
| `emblems` | 65 | 11 |
| `mimetypes` | 522 | 397 |
| `places` | 231 | 208 |
| `preferences` | 242 | 0 |
| `status` | 900 | 0 |
| `animations` | 1 | 0 |
| `emotes` | 34 | 33 |

## How to use it

- Ask for a batch by its ID, for example "do D03". Follow
  [batch-icons.md](batch-icons.md), which also ticks the lines that are done.
- A **D** line is one new icon: `context/name`, then the Breeze file to look at
  (relative to `/usr/share/icons/breeze/`), then the names to link to it.
- **Same-named SVG exists** on a D line: Luna has a master with that name that was
  never rendered under it. Check it first; it may only need rendering.
- An **A** line needs no drawing: `existing Luna icon` <- names to link to it.
- Names without a context prefix belong to the context of the first icon on the line.

## How names were grouped, and what to check

- Names share a line when Breeze links them to the same picture (its 22 px
  version where there is one), when they differ only by `-symbolic`, or when the
  same name is in several contexts. Breeze reuses pictures freely, so check that
  each alias still makes sense for the Luna picture. Split it off if it doesn't.
- **[choose]** on an A line: Luna has different pictures for names that
  Breeze draws the same. The other candidates are listed.
- "Missing" means that the name is in none of the ten sizes in that context. An icon
  drawn in Luna under a name that Breeze doesn't use is not detected, so
  search `icons-svg/` before drawing.
- `emotes` was added to Luna's `index.theme` as a new context with batch D39.
- Not counted, because Luna has the same name in another context and has no such context itself: `animations/process-working`, `emotes/face-smile`.
- `applets/empty` and `applets/applets-template` are placeholders in Breeze and may not be worth drawing.

## Batches

| Batch | Contents | Drawings | Names |
|---|---|---|---|
| D01 (done) | Places | 56 | 121 |
| D02 (done) | Mail | 28 | 84 |
| D03 (done) | Navigation, pan and view controls (1 of 2) | 35 | 96 |
| D04 (done) | Navigation, pan and view controls (2 of 2) | 35 | 100 |
| D05 (done) | Documents, folders, lists and tags | 47 | 116 |
| D06 (done) | Media playback and audio | 53 | 139 |
| D07 (done) | Text formatting | 58 | 165 |
| D08 (done) | Editing and inserting | 53 | 150 |
| D09 (done) | Windows, session, system and notifications | 56 | 119 |
| D10 (done) | Calendar, contacts and PIM | 39 | 119 |
| D11 (done) | File types (1 of 4) | 39 | 104 |
| D12 (done) | File types (2 of 4) | 39 | 54 |
| D13 (done) | File types (3 of 4) | 39 | 82 |
| D14 (done) | File types (4 of 4) | 36 | 93 |
| D15 (done) | Applications (1 of 4) | 42 | 67 |
| D16 (done) | Applications (2 of 4) | 42 | 66 |
| D17 (done) | Applications (3 of 4) | 42 | 78 |
| D18 (done) | Applications (4 of 4) | 41 | 58 |
| D19 (done) | Plasma applets and user pictures | 56 | 59 |
| D20 (done) | Window effects | 41 | 43 |
| D21 (done) | Certificates and barcodes | 11 | 24 |
| D22 (done) | Finance | 52 | 116 |
| D23 (done) | Version control and debugging | 28 | 62 |
| D24 (done) | Flags, games and messaging | 29 | 72 |
| D25 (done) | Tables, cells and borders (1 of 2) | 35 | 94 |
| D26 (done) | Tables, cells and borders (2 of 2) | 34 | 70 |
| D27 (done) | Charts and LabPlot | 50 | 109 |
| D28 (done) | Drawing tools and paint (1 of 2) | 37 | 124 |
| D29 (done) | Drawing tools and paint (2 of 2) | 37 | 95 |
| D30 (done) | Vector nodes, paths and objects (1 of 2) | 37 | 110 |
| D31 (done) | Vector nodes, paths and objects (2 of 2) | 36 | 82 |
| D32 (done) | Alignment, distribution, snapping and transforms (1 of 2) | 36 | 82 |
| D33 (done) | Alignment, distribution, snapping and transforms (2 of 2) | 35 | 96 |
| D34 (done) | Photo and image effects | 35 | 75 |
| D35 (done) | Kdenlive, timeline and keyframes | 31 | 67 |
| D36 (done) | KStars, maps, Step and Krusader | 48 | 104 |
| D37 (done) | Other actions (1 of 2) | 31 | 71 |
| D38 (done) | Other actions (2 of 2) | 30 | 73 |
| D39 (done) | Emotes | 33 | 33 |
| A01 (done) | Aliases: `actions/activities` to `actions/bordertool` | 0 | 150 |
| A02 (done) | Aliases: `actions/bqm-remove` to `actions/dialog-cancel` | 0 | 152 |
| A03 (done) | Aliases: `actions/dialog-messages` to `actions/edit-delete` | 0 | 159 |
| A04 (done) | Aliases: `actions/edit-download` to `actions/go-up` | 0 | 150 |
| A05 (done) | Aliases: `actions/go-up-skip` to `actions/show-menu` | 0 | 152 |
| A06 (done) | Aliases: `actions/swap-panels` to `actions/window-pin` | 0 | 150 |
| A07 (done) | Aliases: `actions/zoom-fit-best` to `mimetypes/image-x-generic` | 0 | 151 |
| A08 (done) | Aliases: `mimetypes/text-x-chdr` to `status/audio-volume-muted` | 0 | 150 |
| A09 (done) | Aliases: `status/battery-profile-balanced` to `status/video-off` | 0 | 107 |

## D01: Places

- [x] `categories/applications-education-science` (`categories/32/applications-education-science.svg`); aliases: applications-education-science-symbolic
- [x] `places/folder-android` (`places/96/folder-android.svg`); aliases: folder-android-symbolic
- [x] `places/folder-appimage` (`places/96/folder-appimage.svg`); aliases: folder-appimage-symbolic
- [x] `places/folder-black` (`places/96/folder-black.svg`); aliases: folder-black-symbolic
- [x] `places/folder-blender` (`places/96/folder-blender.svg`); aliases: folder-blender-symbolic
- [x] `places/folder-blue` (`places/96/folder-blue.svg`); aliases: folder-blue-symbolic
- [x] `places/folder-brown` (`places/96/folder-brown.svg`); aliases: folder-brown-symbolic
- [x] `places/folder-build` (`places/96/folder-build.svg`); aliases: folder-build-symbolic
- [x] `places/folder-calculate` (`places/96/folder-calculate.svg`); aliases: folder-calculate-symbolic
- [x] `places/folder-chart` (`places/96/folder-chart.svg`); aliases: folder-chart-symbolic
- [x] `places/folder-crash` (`places/96/folder-crash.svg`); aliases: folder-crash-symbolic
- [x] `places/folder-cyan` (`places/96/folder-cyan.svg`); aliases: folder-cyan-symbolic
- [x] `places/folder-database` (`places/96/folder-database.svg`); aliases: folder-database-symbolic
- [x] `places/folder-deb` (`places/96/folder-deb.svg`); aliases: folder-deb-symbolic
- [x] `places/folder-design` (`places/96/folder-design.svg`); aliases: folder-design-symbolic
- [x] `places/folder-desktop` (`places/96/folder-desktop.svg`); aliases: folder-desktop-symbolic
- [x] `places/folder-docker` (`places/96/folder-docker.svg`); aliases: folder-docker-symbolic
- [x] `places/folder-drawing` (`places/96/folder-drawing.svg`); aliases: folder-drawing-symbolic
- [x] `places/folder-extension` (`places/96/folder-extension.svg`); aliases: folder-extension-symbolic
- [x] `places/folder-gdrive` (`places/96/folder-gdrive.svg`); aliases: folder-gdrive-symbolic
- [x] `places/folder-git` (`places/96/folder-git.svg`); aliases: folder-git-symbolic
- [x] `places/folder-godot` (`places/96/folder-godot.svg`); aliases: folder-godot-symbolic
- [x] `places/folder-green` (`places/96/folder-green.svg`); aliases: folder-green-symbolic
- [x] `places/folder-grey` (`places/96/folder-grey.svg`); aliases: folder-grey-symbolic
- [x] `places/folder-important` (`places/96/folder-important.svg`); aliases: folder-important-symbolic, emblems/emblem-important-symbolic
- [x] `places/folder-java` (`places/96/folder-java.svg`); aliases: folder-java-symbolic
- [x] `places/folder-language` (`places/96/folder-language.svg`); aliases: folder-language-symbolic
- [x] `places/folder-locked` (`places/96/folder-locked.svg`); aliases: certificate-server, certificate-server-symbolic, folder-locked-symbolic
- [x] `places/folder-log` (`places/96/folder-log.svg`); aliases: folder-log-symbolic
- [x] `places/folder-mac` (`places/96/folder-mac.svg`); aliases: folder-mac-symbolic
- [x] `places/folder-magenta` (`places/96/folder-magenta.svg`); aliases: folder-magenta-symbolic
- [x] `places/folder-mail` (`places/96/folder-mail.svg`); aliases: folder-mail-symbolic
- [x] `places/folder-network` (`places/96/folder-network.svg`); aliases: folder-network-symbolic, org.xfce.gigolo, org.xfce.gigolo-symbolic
- [x] `places/folder-notes` (`places/96/folder-notes.svg`); aliases: folder-notes-symbolic
- [x] `places/folder-orange` (`places/96/folder-orange.svg`); aliases: folder-orange-symbolic
- [x] `places/folder-paint` (`places/96/folder-paint.svg`); aliases: folder-paint-symbolic
- [x] `places/folder-podcast` (`places/96/folder-podcast.svg`); aliases: folder-podcast-symbolic
- [x] `places/folder-presentation` (`places/96/folder-presentation.svg`); aliases: folder-presentation-symbolic
- [x] `places/folder-red` (`places/96/folder-red.svg`); aliases: folder-red-symbolic
- [x] `places/folder-root` (`places/96/folder-root.svg`); aliases: folder-root-symbolic
- [x] `places/folder-rpm` (`places/96/folder-rpm.svg`); aliases: folder-rpm-symbolic
- [x] `places/folder-sign` (`places/96/folder-sign.svg`); aliases: folder-sign-symbolic
- [x] `places/folder-snap` (`places/96/folder-snap.svg`); aliases: folder-snap-symbolic
- [x] `places/folder-table` (`places/96/folder-table.svg`); aliases: folder-table-symbolic
- [x] `places/folder-tar` (`places/96/folder-tar.svg`); aliases: folder-tar-symbolic
- [x] `places/folder-temp` (`places/96/folder-temp.svg`); aliases: folder-recent, folder-recent-symbolic, folder-temp-symbolic
- [x] `places/folder-templates` (`places/96/folder-templates.svg`); aliases: folder-templates-symbolic
- [x] `places/folder-text` (`places/96/folder-text.svg`); aliases: folder-text-symbolic, folder-txt, folder-txt-symbolic
- [x] `places/folder-trash` (`places/96/folder-trash.svg`); aliases: folder-trash-symbolic
- [x] `places/folder-violet` (`places/96/folder-violet.svg`); aliases: folder-violet-symbolic
- [x] `places/folder-windows` (`places/96/folder-windows.svg`); aliases: folder-windows-symbolic
- [x] `places/folder-yellow` (`places/96/folder-yellow.svg`); aliases: folder-yellow-symbolic
- [x] `places/mail-folder-inbox` (`places/24/mail-folder-inbox.svg`); aliases: mail-folder-inbox-symbolic
- [x] `places/mail-folder-outbox` (`places/24/mail-folder-outbox.svg`); aliases: mail-folder-outbox-symbolic, mail-outbox-symbolic
- [x] `places/mail-message` (`places/24/mail-message.svg`); aliases: mail-message-symbolic; done as links to `apps/mail-client`
- [x] `places/start-here-kde-neon` (`places/128/start-here-kde-neon.svg`)

## D02: Mail

- [x] `actions/mail-encrypted-full` (`actions/32/mail-encrypted-full.svg`); aliases: mail-encrypted, mail-encrypted-full-symbolic, mail-encrypted-symbolic
- [x] `actions/mail-encrypted-part` (`actions/32/mail-encrypted-part.svg`); aliases: mail-encrypted-part-symbolic
- [x] `actions/mail-flag` (`actions/32/mail-flag.svg`); aliases: mail-flag-symbolic
- [x] `actions/mail-forward` (`actions/32/mail-forward.svg`); aliases: mail-forward-symbolic
- [x] `actions/mail-forward-custom` (`actions/16/mail-forward-custom.svg`); aliases: mail-forward-custom-symbolic
- [x] `actions/mail-forwarded` (`actions/32/mail-forwarded.svg`); aliases: mail-forwarded-symbolic, umbr-coll-message-synchronous, umbr-coll-message-synchronous-symbolic, umbr-message-synchronous, umbr-message-synchronous-symbolic
- [x] `actions/mail-forwarded-replied` (`actions/32/mail-forwarded-replied.svg`); aliases: mail-forwarded-replied-symbolic, umbr-coll-message-asynchronous, umbr-coll-message-asynchronous-symbolic, umbr-message-asynchronous, umbr-message-asynchronous-symbolic
- [x] `actions/mail-invitation` (`actions/32/mail-invitation.svg`); aliases: mail-invitation-symbolic
- [x] `actions/mail-mark-important` (`actions/32/mail-mark-important.svg`); aliases: mail-mark-important-symbolic
- [x] `actions/mail-mark-junk` (`actions/32/mail-mark-junk.svg`); aliases: mail-mark-junk-symbolic, umbr-message-lost, umbr-message-lost-symbolic
- [x] `actions/mail-mark-notjunk` (`actions/32/mail-mark-notjunk.svg`); aliases: mail-mark-notjunk-symbolic, umbr-message-found, umbr-message-found-symbolic
- [x] `actions/mail-mark-task` (`actions/24/mail-mark-task.svg`); aliases: mail-mark-task-symbolic, mail-task, mail-task-symbolic
- [x] `actions/mail-meeting-request-reply` (`actions/32/mail-meeting-request-reply.svg`); aliases: mail-meeting-request-reply-symbolic
- [x] `actions/mail-message-new` (`actions/32/mail-message-new.svg`); aliases: mail-message-new-symbolic
- [x] `actions/mail-message-new-list` (`actions/32/mail-message-new-list.svg`); aliases: mail-message-new-list-symbolic
- [x] `actions/mail-queue` (`actions/32/mail-queue.svg`); aliases: mail-queue-symbolic, mail-queued, mail-queued-symbolic
- [x] `actions/mail-receive` (`actions/24/mail-receive.svg`); aliases: mail-inbox-symbolic, mail-receive-symbolic, mail-send-receive-symbolic
- [x] `actions/mail-reply-all` (`actions/32/mail-reply-all.svg`); aliases: mail-reply-all-symbolic
- [x] `actions/mail-reply-author` (`actions/16/mail-reply-author.svg`); aliases: mail-reply-author-symbolic
- [x] `actions/mail-reply-custom` (`actions/32/mail-reply-custom.svg`); aliases: mail-reply-custom-symbolic
- [x] `actions/mail-reply-custom-all` (`actions/32/mail-reply-custom-all.svg`); aliases: mail-reply-custom-all-symbolic
- [x] `actions/mail-reply-list` (`actions/32/mail-reply-list.svg`); aliases: mail-reply-list-symbolic
- [x] `actions/mail-send` (`actions/32/mail-send.svg`); aliases: mail-send-symbolic, mail-sent, mail-sent-symbolic, places/mail-folder-sent, places/mail-folder-sent-symbolic
- [x] `actions/mail-signature-unknown` (`actions/32/mail-signature-unknown.svg`); aliases: mail-signature-unknown-symbolic
- [x] `actions/mail-signed-full` (`actions/32/mail-signed-full.svg`); aliases: mail-signed, mail-signed-full-symbolic, mail-signed-fully, mail-signed-fully-symbolic, mail-signed-symbolic
- [x] `actions/mail-signed-part` (`actions/32/mail-signed-part.svg`); aliases: mail-signed-part-symbolic
- [x] `actions/mail-signed-verified` (`actions/32/mail-signed-verified.svg`); aliases: mail-signed-verified-symbolic
- [x] `actions/mail-tagged` (`actions/32/mail-tagged.svg`); aliases: mail-tagged-symbolic

## D03: Navigation, pan and view controls (1 of 2)

- [x] `actions/drag-handle-symbolic` (`actions/16/drag-handle-symbolic.svg`)
- [x] `actions/drag-surface` (`actions/24/drag-surface.svg`); aliases: drag-surface-symbolic
- [x] `actions/expand-all` (`actions/32/expand-all.svg`); aliases: expand-all-symbolic, window-unshade, window-unshade-symbolic
- [x] `actions/go-bottom` (`actions/32/go-bottom.svg`); aliases: go-bottom-symbolic
- [x] `actions/go-first` (`actions/32/go-first.svg`); aliases: go-first-symbolic, go-first-view, go-first-view-page, go-first-view-page-symbolic, go-first-view-symbolic, go-last-rtl-symbolic, go-last-symbolic-rtl
- [x] `actions/go-jump` (`actions/32/go-jump.svg`); aliases: go-jump-locationbar, go-jump-locationbar-symbolic, go-jump-rtl-symbolic, go-jump-symbolic, kr_jumpback, kr_jumpback-symbolic
- [x] `actions/go-jump-declaration` (`actions/24/go-jump-declaration.svg`); aliases: go-jump-declaration-symbolic
- [x] `actions/go-jump-definition` (`actions/24/go-jump-definition.svg`); aliases: go-jump-definition-symbolic, kr_setjumpback, kr_setjumpback-symbolic
- [x] `actions/go-last` (`actions/32/go-last.svg`); aliases: go-first-rtl-symbolic, go-first-symbolic-rtl, go-last-symbolic, go-last-view, go-last-view-page, go-last-view-page-symbolic, go-last-view-symbolic
- [x] `actions/go-next-context` (`actions/24/go-next-context.svg`); aliases: go-next-context-symbolic
- [x] `actions/go-next-use` (`actions/24/go-next-use.svg`); aliases: go-next-use-symbolic
- [x] `actions/go-parent-folder` (`actions/32/go-parent-folder.svg`); aliases: go-parent-folder-symbolic
- [x] `actions/go-previous-context` (`actions/24/go-previous-context.svg`); aliases: go-previous-context-symbolic
- [x] `actions/go-previous-use` (`actions/24/go-previous-use.svg`); aliases: go-previous-use-symbolic
- [x] `actions/go-top` (`actions/32/go-top.svg`); aliases: go-top-symbolic
- [x] `actions/handle-move` (`actions/24/handle-move.svg`); aliases: handle-move-symbolic
- [x] `actions/handle-sort` (`actions/24/handle-sort.svg`); aliases: handle-sort-symbolic
- [x] `actions/home` (`actions/48/home.svg`); **same-named SVG exists:** `icons-svg/places/home.svg`
- [x] `actions/overflow-menu` (`actions/32/overflow-menu.svg`); aliases: overflow-menu-symbolic, view-more-symbolic
- [x] `actions/overflow-menu-left` (`actions/24/overflow-menu-left.svg`); aliases: handle-left, handle-left-symbolic, overflow-menu-left-symbolic
- [x] `actions/overflow-menu-right` (`actions/24/overflow-menu-right.svg`); aliases: handle-right, handle-right-symbolic, overflow-menu-right-symbolic
- [x] `actions/page-2sides` (`actions/24/page-2sides.svg`); aliases: page-2sides-symbolic, view-dual-symbolic
- [x] `actions/page-3sides` (`actions/24/page-3sides.svg`); aliases: page-3sides-symbolic
- [x] `actions/page-4sides` (`actions/24/page-4sides.svg`); aliases: page-4sides-symbolic
- [x] `actions/page-simple` (`actions/24/page-simple.svg`); aliases: page-simple-symbolic
- [x] `actions/pan-down-symbolic` (`actions/16/pan-down-symbolic.svg`)
- [x] `actions/pan-end-symbolic` (`actions/16/pan-end-symbolic.svg`); aliases: pan-start-symbolic-rtl
- [x] `actions/pan-start-symbolic` (`actions/16/pan-start-symbolic.svg`); aliases: pan-end-symbolic-rtl
- [x] `actions/pan-up-symbolic` (`actions/16/pan-up-symbolic.svg`)
- [x] `actions/panel-fit-height` (`actions/24/panel-fit-height.svg`)
- [x] `actions/panel-fit-width` (`actions/24/panel-fit-width.svg`)
- [x] `actions/sidebar-collapse-left` (`actions/24/sidebar-collapse-left.svg`); aliases: sidebar-collapse, sidebar-collapse-left-symbolic, sidebar-collapse-symbolic
- [x] `actions/sidebar-collapse-right` (`actions/24/sidebar-collapse-right.svg`); aliases: sidebar-collapse-right-symbolic
- [x] `actions/sidebar-expand-left` (`actions/24/sidebar-expand-left.svg`); aliases: sidebar-expand, sidebar-expand-left-symbolic, sidebar-expand-symbolic, sidebar-show-symbolic
- [x] `actions/sidebar-expand-right` (`actions/24/sidebar-expand-right.svg`); aliases: sidebar-expand-right-symbolic

## D04: Navigation, pan and view controls (2 of 2)

- [x] `actions/upindicator` (`actions/24/upindicator.svg`); aliases: upindicator-symbolic
- [x] `actions/view-catalog` (`actions/24/view-catalog.svg`); aliases: view-catalog-symbolic
- [x] `actions/view-close` (`actions/24/view-close.svg`); aliases: view-close-symbolic
- [x] `actions/view-file-columns` (`actions/24/view-file-columns.svg`); aliases: view-file-columns-symbolic
- [x] `actions/view-form` (`actions/24/view-form.svg`); aliases: view-form-symbolic
- [x] `actions/view-form-action` (`actions/24/view-form-action.svg`); aliases: view-form-action-symbolic
- [x] `actions/view-grid` (`actions/24/view-grid.svg`); aliases: kstars_guides, kstars_guides-symbolic, show-grid, show-grid-symbolic, view-app-grid-symbolic, view-grid-symbolic
- [x] `actions/view-list-text` (`actions/32/view-list-text.svg`); aliases: view-list-text-symbolic, x-shape-text, x-shape-text-symbolic
- [x] `actions/view-multiple-objects` (`actions/24/view-multiple-objects.svg`); aliases: view-multiple-objects-symbolic
- [x] `actions/view-pages-continuous` (`actions/24/view-pages-continuous.svg`); aliases: view-pages-continuous-symbolic
- [x] `actions/view-pages-facing` (`actions/24/view-pages-facing.svg`); aliases: view-pages-facing-symbolic
- [x] `actions/view-pages-facing-first-centered` (`actions/24/view-pages-facing-first-centered.svg`); aliases: view-pages-facing-first-centered-symbolic
- [x] `actions/view-pages-overview` (`actions/24/view-pages-overview.svg`); aliases: view-pages-overview-symbolic
- [x] `actions/view-private` (`actions/16/view-private.svg`); aliases: view-private-symbolic
- [x] `actions/view-readermode` (`actions/16/view-readermode.svg`); aliases: accessories-dictionary-symbolic, view-readermode-symbolic
- [x] `actions/view-readermode-active` (`actions/16/view-readermode-active.svg`); aliases: view-readermode-active-symbolic
- [x] `actions/view-restore` (`actions/24/view-restore.svg`); aliases: view-restore-symbolic
- [x] `actions/view-sort-ascending-name` (`actions/32/view-sort-ascending-name.svg`); aliases: sort-name, sort-name-symbolic, view-sort-ascending-name-symbolic
- [x] `actions/view-sort-descending-name` (`actions/32/view-sort-descending-name.svg`); aliases: view-sort-descending-name-symbolic
- [x] `actions/view-split-effect` (`actions/24/view-split-effect.svg`); aliases: view-split-effect-symbolic
- [x] `actions/view-split-top-bottom` (`actions/24/view-split-top-bottom.svg`); aliases: view-split-top-bottom-symbolic
- [x] `actions/view-table-of-contents-rtl` (`actions/24/view-table-of-contents-rtl.svg`); aliases: view-table-of-contents-rtl-symbolic
- [x] `actions/view-web-browser-dom-tree` (`actions/24/view-web-browser-dom-tree.svg`); aliases: view-web-browser-dom-tree-symbolic
- [x] `actions/y-zoom-in` (`actions/32/y-zoom-in.svg`); aliases: labplot-zoom-in-y, labplot-zoom-in-y-symbolic, y-zoom-in-symbolic, zoom-in-y, zoom-in-y-symbolic
- [x] `actions/zone-in` (`actions/24/zone-in.svg`); aliases: zone-in-symbolic
- [x] `actions/zone-out` (`actions/24/zone-out.svg`); aliases: zone-out-symbolic
- [x] `actions/zoom` (`actions/32/zoom.svg`); aliases: zoom-symbolic
- [x] `actions/zoom-1-to-2` (`actions/32/zoom-1-to-2.svg`); aliases: zoom-1-to-2-symbolic, zoom-double-size, zoom-double-size-symbolic
- [x] `actions/zoom-2-to-1` (`actions/32/zoom-2-to-1.svg`); aliases: zoom-2-to-1-symbolic, zoom-half-size, zoom-half-size-symbolic
- [x] `actions/zoom-in-x` (`actions/32/zoom-in-x.svg`); aliases: labplot-zoom-in-x, labplot-zoom-in-x-symbolic, x-zoom-in, x-zoom-in-symbolic, zoom-in-x-symbolic
- [x] `actions/zoom-next` (`actions/32/zoom-next.svg`); aliases: zoom-next-symbolic
- [x] `actions/zoom-out-x` (`actions/32/zoom-out-x.svg`); aliases: labplot-zoom-out-x, labplot-zoom-out-x-symbolic, x-zoom-out, x-zoom-out-symbolic, zoom-out-x-symbolic
- [x] `actions/zoom-out-y` (`actions/32/zoom-out-y.svg`); aliases: labplot-zoom-out-y, labplot-zoom-out-y-symbolic, y-zoom-out, y-zoom-out-symbolic, zoom-out-y-symbolic
- [x] `actions/zoom-pixels` (`actions/32/zoom-pixels.svg`); aliases: zoom-pixels-symbolic
- [x] `actions/zoom-previous` (`actions/32/zoom-previous.svg`); aliases: zoom-previous-symbolic

## D05: Documents, folders, lists and tags

- [x] `actions/bookmarks-bookmarked` (`actions/32/bookmarks-bookmarked.svg`); aliases: bookmarks-bookmarked-symbolic
- [x] `actions/dialog-input-devices` (`actions/24/dialog-input-devices.svg`); aliases: dialog-input-devices-symbolic
- [x] `actions/dialog-layers` (`actions/16/dialog-layers.svg`); aliases: dialog-layers-symbolic
- [x] `actions/dialog-rows-and-columns` (`actions/16/dialog-rows-and-columns.svg`); aliases: dialog-rows-and-columns-symbolic
- [x] `actions/dialog-tile-clones` (`actions/16/dialog-tile-clones.svg`); aliases: dialog-tile-clones-symbolic
- [x] `actions/dialog-xml-editor` (`actions/24/dialog-xml-editor.svg`); aliases: dialog-xml-editor-symbolic
- [x] `actions/document-compareleft` (`actions/16/document-compareleft.svg`); aliases: document-compareleft-symbolic
- [x] `actions/document-compareright` (`actions/16/document-compareright.svg`); aliases: document-compareright-symbolic
- [x] `actions/document-edit-decrypt` (`actions/32/document-edit-decrypt.svg`); aliases: document-edit-decrypt-symbolic
- [x] `actions/document-edit-decrypt-verify` (`actions/32/document-edit-decrypt-verify.svg`); aliases: document-edit-decrypt-verify-symbolic
- [x] `actions/document-edit-encrypt` (`actions/32/document-edit-encrypt.svg`); aliases: document-edit-encrypt-symbolic
- [x] `actions/document-edit-sign-encrypt` (`actions/32/document-edit-sign-encrypt.svg`); aliases: document-edit-sign-encrypt-symbolic
- [x] `actions/document-new-from-template` (`actions/32/document-new-from-template.svg`); aliases: document-new-from-template-symbolic, template, template-symbolic
- [x] `actions/document-page-setup-symbolic` (`actions/16/document-page-setup-symbolic.svg`)
- [x] `actions/document-replace` (`actions/32/document-replace.svg`); aliases: document-replace-symbolic
- [x] `actions/document-revert` (`actions/32/document-revert.svg`); aliases: document-revert-symbolic, kt-restore-defaults, kt-restore-defaults-symbolic
- [x] `actions/document-revert-symbolic-rtl` (`actions/16/document-revert-symbolic-rtl.svg`)
- [x] `actions/document-save-as-template` (`actions/24/document-save-as-template.svg`); aliases: document-save-as-template-symbolic
- [x] `actions/document-scan` (`actions/24/document-scan.svg`); aliases: document-scan-symbolic
- [x] `actions/document-send-rtl` (`actions/24/document-send-rtl.svg`); aliases: document-send-symbolic-rtl
- [x] `actions/document-swap` (`actions/24/document-swap.svg`); aliases: document-swap-symbolic
- [x] `actions/document-unequal` (`actions/16/document-unequal.svg`); aliases: document-unequal-symbolic
- [x] `actions/favorite` (`actions/24/favorite.svg`); aliases: favorite-symbolic
- [x] `actions/favorite-favorited` (`actions/24/favorite-favorited.svg`); aliases: favorite-favorited-symbolic
- [x] `actions/favorite-genres-amarok` (`actions/24/favorite-genres-amarok.svg`); aliases: favorite-genres-amarok-symbolic, filename-genre-amarok, filename-genre-amarok-symbolic, view-media-genre, view-media-genre-symbolic
- [x] `actions/folder-add` (`actions/24/folder-add.svg`); aliases: folder-add-symbolic
- [x] `actions/folder-edit-sign-decrypted` (`actions/24/folder-edit-sign-decrypted.svg`); aliases: folder-edit-sign-decrypted-symbolic, places/folder-decrypted, places/folder-decrypted-symbolic
- [x] `actions/folder-edit-sign-encrypt` (`actions/32/folder-edit-sign-encrypt.svg`); aliases: folder-edit-sign-encrypt-symbolic, places/folder-encrypted, places/folder-encrypted-symbolic
- [x] `actions/folder-open-recent` (`actions/24/folder-open-recent.svg`); aliases: folder-open-recent-symbolic
- [x] `actions/folder-stash` (`actions/24/folder-stash.svg`); aliases: folder-stash-symbolic
- [x] `actions/folder-sync` (`actions/32/folder-sync.svg`); aliases: dirsync, dirsync-symbolic, folder-sync-symbolic, emblems/emblem-synchronizing-symbolic
- [x] `actions/like-liked` (`actions/24/like-liked.svg`); aliases: like-liked-symbolic
- [x] `actions/list-add-font` (`actions/24/list-add-font.svg`); aliases: list-add-font-symbolic
- [x] `actions/list-add-user` (`actions/24/list-add-user.svg`); aliases: list-add-user-symbolic, list-resource-add, list-resource-add-symbolic
- [x] `actions/list-remove-user` (`actions/24/list-remove-user.svg`); aliases: list-remove-user-symbolic
- [x] `actions/open-link` (`actions/24/open-link.svg`); aliases: external-link-symbolic, open-link-symbolic
- [x] `actions/open-link-rtl` (`actions/24/open-link-rtl.svg`); aliases: open-link-symbolic-rtl
- [x] `actions/project-defaults` (`actions/24/project-defaults.svg`); aliases: project-defaults-symbolic
- [x] `actions/project-development-close` (`actions/24/project-development-close.svg`); aliases: project-development-close-all, project-development-close-all-symbolic, project-development-close-symbolic
- [x] `actions/project-development-new-template` (`actions/24/project-development-new-template.svg`); aliases: project-development-new-template-symbolic
- [x] `actions/quickopen-class` (`actions/24/quickopen-class.svg`); aliases: quickopen-class-symbolic
- [x] `actions/quickopen-file` (`actions/24/quickopen-file.svg`); aliases: quickopen-file-symbolic
- [x] `actions/quickopen-function` (`actions/24/quickopen-function.svg`); aliases: quick, quick-symbolic, quickopen-function-symbolic
- [x] `actions/remove-link` (`actions/24/remove-link.svg`); aliases: gnumeric-link-delete, gnumeric-link-delete-symbolic, remove-link-symbolic
- [x] `actions/tag-recents` (`actions/24/tag-recents.svg`); aliases: tag-recents-symbolic
- [x] `actions/upload-later` (`actions/24/upload-later.svg`); aliases: upload-later-symbolic
- [x] `actions/upload-media` (`actions/24/upload-media.svg`); aliases: upload-media-symbolic

## D06: Media playback and audio

- [x] `actions/filename-and-amarok` (`actions/24/filename-and-amarok.svg`); aliases: filename-and-amarok-symbolic
- [x] `actions/filename-dash-amarok` (`actions/24/filename-dash-amarok.svg`); aliases: filename-dash-amarok-symbolic
- [x] `actions/filename-discnumber-amarok` (`actions/24/filename-discnumber-amarok.svg`); aliases: filename-discnumber-amarok-symbolic, filename-track-amarok, filename-track-amarok-symbolic
- [x] `actions/filename-divider` (`actions/24/filename-divider.svg`); aliases: filename-divider-symbolic
- [x] `actions/filename-dot-amarok` (`actions/24/filename-dot-amarok.svg`); aliases: filename-dot-amarok-symbolic
- [x] `actions/filename-filetype-amarok` (`actions/24/filename-filetype-amarok.svg`); aliases: filename-filetype-amarok-symbolic, view-media-track, view-media-track-symbolic
- [x] `actions/filename-group-length` (`actions/24/filename-group-length.svg`); aliases: filename-group-length-symbolic
- [x] `actions/filename-group-tracks` (`actions/24/filename-group-tracks.svg`); aliases: filename-group-tracks-symbolic
- [x] `actions/filename-initial-amarok` (`actions/24/filename-initial-amarok.svg`); aliases: filename-initial-amarok-symbolic
- [x] `actions/filename-moodbar` (`actions/24/filename-moodbar.svg`); aliases: filename-moodbar-symbolic
- [x] `actions/filename-slash-amarok` (`actions/24/filename-slash-amarok.svg`); aliases: filename-slash-amarok-symbolic
- [x] `actions/filename-space-amarok` (`actions/24/filename-space-amarok.svg`); aliases: filename-space-amarok-symbolic
- [x] `actions/filename-title-amarok` (`actions/24/filename-title-amarok.svg`); aliases: filename-title-amarok-symbolic
- [x] `actions/filename-underscore-amarok` (`actions/24/filename-underscore-amarok.svg`); aliases: filename-underscore-amarok-symbolic
- [x] `actions/media-album-cover-manager-amarok` (`actions/24/media-album-cover-manager-amarok.svg`); aliases: filename-album-amarok, filename-album-amarok-symbolic, media-album-cover, media-album-cover-manager-amarok-symbolic, media-album-cover-symbolic, nocover, nocover-symbolic, view-media-album-cover, view-media-album-cover-symbolic, x-clementine-album, x-clementine-album-symbolic, x-clementine-albums, x-clementine-albums-symbolic
- [x] `actions/media-album-track` (`actions/24/media-album-track.svg`); aliases: media-album-track-symbolic
- [x] `actions/media-default-track` (`actions/64/media-default-track.svg`); **same-named SVG exists:** `icons-svg/actions/player/media-default-track.svg`
- [x] `actions/media-eject` (`actions/32/media-eject.svg`); aliases: media-eject-symbolic
- [x] `actions/media-mount` (`actions/24/media-mount.svg`); aliases: media-mount-symbolic
- [x] `actions/media-playlist-append` (`actions/24/media-playlist-append.svg`); aliases: media-playlist-append-symbolic
- [x] `actions/media-playlist-append-next` (`actions/24/media-playlist-append-next.svg`); aliases: media-playlist-append-next-symbolic
- [x] `actions/media-playlist-normal` (`actions/32/media-playlist-normal.svg`); aliases: media-playlist-no-shuffle, media-playlist-no-shuffle-symbolic, media-playlist-normal-symbolic
- [x] `actions/media-playlist-play` (`actions/24/media-playlist-play.svg`); aliases: media-playlist-play-symbolic
- [x] `actions/media-random-albums-amarok` (`actions/24/media-random-albums-amarok.svg`); aliases: media-random-albums-amarok-symbolic
- [x] `actions/media-random-tracks-amarok` (`actions/24/media-random-tracks-amarok.svg`); aliases: media-random-tracks-amarok-symbolic
- [x] `actions/media-record` (`actions/32/media-record.svg`); aliases: media-record-symbolic
- [x] `actions/media-repeat-album-amarok` (`actions/24/media-repeat-album-amarok.svg`); aliases: media-album-repeat-amarok, media-album-repeat-amarok-symbolic, media-repeat-album-amarok-symbolic
- [x] `actions/media-repeat-none` (`actions/32/media-repeat-none.svg`); aliases: media-repeat-none-symbolic
- [x] `actions/media-seek-backward` (`actions/32/media-seek-backward.svg`); aliases: media-seek-backward-symbolic
- [x] `actions/media-seek-forward` (`actions/32/media-seek-forward.svg`); aliases: media-seek-forward-symbolic
- [x] `actions/media-track-queue-amarok` (`actions/24/media-track-queue-amarok.svg`); aliases: media-track-queue-amarok-symbolic
- [x] `actions/media-track-show-active` (`actions/24/media-track-show-active.svg`); aliases: media-show-active-track-amarok, media-show-active-track-amarok-symbolic, media-track-show-active-symbolic, music-amarok, music-amarok-symbolic
- [x] `actions/media-view-subtitles-symbolic` (`actions/16/media-view-subtitles-symbolic.svg`)
- [x] `actions/minuet-chords` (`actions/24/minuet-chords.svg`); aliases: minuet-chords-symbolic
- [x] `actions/minuet-intervals` (`actions/24/minuet-intervals.svg`); aliases: minuet-intervals-symbolic
- [x] `actions/minuet-rhythms` (`actions/24/minuet-rhythms.svg`); aliases: minuet-rhythms-symbolic
- [x] `actions/minuet-scales` (`actions/24/minuet-scales.svg`); aliases: minuet-scales-symbolic
- [x] `actions/music-note-16th` (`actions/24/music-note-16th.svg`); aliases: lilypond, lilypond-symbolic, music-note-16th-symbolic
- [x] `actions/new-audio-alarm` (`actions/24/new-audio-alarm.svg`); aliases: new-audio-alarm-symbolic
- [x] `actions/repeat` (`actions/24/repeat.svg`); aliases: repeat-symbolic
- [x] `actions/similarartists-amarok` (`actions/24/similarartists-amarok.svg`); aliases: similarartists-amarok-symbolic, view-media-similarartists, view-media-similarartists-symbolic
- [x] `actions/smiley` (`actions/24/smiley.svg`); aliases: smiley-symbolic
- [x] `actions/smiley-add` (`actions/24/smiley-add.svg`); aliases: smiley-add-symbolic
- [x] `actions/smiley-shape` (`actions/24/smiley-shape.svg`); aliases: smiley-shape-symbolic
- [x] `actions/speaker` (`actions/24/speaker.svg`); aliases: speaker-symbolic
- [x] `actions/tools-media-optical-burn-image` (`actions/24/tools-media-optical-burn-image.svg`); aliases: tools-media-optical-burn-image-symbolic
- [x] `actions/tools-media-optical-copy` (`actions/24/tools-media-optical-copy.svg`); aliases: tools-media-optical-copy-symbolic
- [x] `actions/tools-media-optical-erase` (`actions/24/tools-media-optical-erase.svg`); aliases: tools-media-optical-erase-symbolic
- [x] `actions/tools-rip-video-dvd` (`actions/24/tools-rip-video-dvd.svg`); aliases: tools-rip-video-dvd-symbolic
- [x] `actions/video-symbolic` (`actions/24/video-symbolic.svg`); aliases: kdenlive-show-video, kdenlive-show-video-symbolic, videoclip-amarok, videoclip-amarok-symbolic
- [x] `actions/view-media-equalizer` (`actions/24/view-media-equalizer.svg`); aliases: view-media-equalizer-symbolic
- [x] `actions/view-media-title` (`actions/24/view-media-title.svg`); aliases: view-media-title-symbolic
- [x] `actions/waveform` (`actions/24/waveform.svg`); aliases: filename-sample-rate, filename-sample-rate-symbolic, view-media-visualization, view-media-visualization-symbolic, waveform-symbolic

## D07: Text formatting

- [x] `actions/font-disable` (`actions/24/font-disable.svg`); aliases: font-disable-symbolic
- [x] `actions/font-enable` (`actions/24/font-enable.svg`); aliases: font-enable-symbolic
- [x] `actions/format-align-vertical-bottom` (`actions/24/format-align-vertical-bottom.svg`); aliases: format-align-vertical-bottom-symbolic
- [x] `actions/format-align-vertical-center` (`actions/24/format-align-vertical-center.svg`); aliases: format-align-vertical-center-symbolic
- [x] `actions/format-align-vertical-top` (`actions/24/format-align-vertical-top.svg`); aliases: format-align-vertical-top-symbolic
- [x] `actions/format-currency` (`actions/24/format-currency.svg`); aliases: format-currency-symbolic
- [x] `actions/format-font-size-less` (`actions/24/format-font-size-less.svg`); aliases: font-size-down, font-size-down-symbolic, format-font-size-less-symbolic
- [x] `actions/format-font-size-more` (`actions/24/format-font-size-more.svg`); aliases: font-size-up, font-size-up-symbolic, format-font-size-more-symbolic
- [x] `actions/format-indent-less` (`actions/24/format-indent-less.svg`); aliases: format-indent-less-symbolic, format-indent-more-rtl-symbolic, format-indent-more-symbolic-rtl
- [x] `actions/format-indent-more` (`actions/24/format-indent-more.svg`); aliases: format-indent-less-rtl-symbolic, format-indent-less-symbolic-rtl, format-indent-more-symbolic
- [x] `actions/format-justify-center` (`actions/24/format-justify-center.svg`); aliases: format-justify-center-symbolic
- [x] `actions/format-justify-fill` (`actions/24/format-justify-fill.svg`); aliases: format-justify-fill-symbolic
- [x] `actions/format-justify-left` (`actions/24/format-justify-left.svg`); aliases: format-justify-left-symbolic
- [x] `actions/format-justify-right` (`actions/24/format-justify-right.svg`); aliases: format-justify-right-symbolic
- [x] `actions/format-line-spacing-double` (`actions/24/format-line-spacing-double.svg`); aliases: format-line-spacing-double-symbolic, medskip, medskip-symbolic
- [x] `actions/format-line-spacing-normal` (`actions/24/format-line-spacing-normal.svg`); aliases: format-line-spacing-normal-symbolic, smallskip, smallskip-symbolic
- [x] `actions/format-list-ordered` (`actions/24/format-list-ordered.svg`); aliases: enumerate, enumerate-symbolic, format-list-ordered-symbolic, makeidx, makeidx-symbolic, media-standard-track-progression-amarok, media-standard-track-progression-amarok-symbolic
- [x] `actions/format-list-unordered` (`actions/24/format-list-unordered.svg`); aliases: format-list-unordered-symbolic
- [x] `actions/format-number-percent` (`actions/24/format-number-percent.svg`); aliases: format-number-percent-symbolic
- [x] `actions/format-precision-less` (`actions/24/format-precision-less.svg`); aliases: format-precision-less-symbolic
- [x] `actions/format-precision-more` (`actions/24/format-precision-more.svg`); aliases: format-precision-more-symbolic
- [x] `actions/format-text-blockquote` (`actions/24/format-text-blockquote.svg`); aliases: format-text-blockquote-symbolic
- [x] `actions/format-text-capitalize` (`actions/24/format-text-capitalize.svg`); aliases: format-text-capitalize-symbolic
- [x] `actions/format-text-color` (`actions/24/format-text-color.svg`); aliases: format-text-color-symbolic
- [x] `actions/format-text-direction-horizontal` (`actions/24/format-text-direction-horizontal.svg`); aliases: format-text-direction-horizontal-symbolic
- [x] `actions/format-text-direction-ltr` (`actions/24/format-text-direction-ltr.svg`); aliases: format-text-direction-ltr-symbolic, format-text-direction-symbolic
- [x] `actions/format-text-direction-rtl` (`actions/24/format-text-direction-rtl.svg`); aliases: format-text-direction-rtl-symbolic, format-text-direction-symbolic-rtl
- [x] `actions/format-text-direction-vertical` (`actions/24/format-text-direction-vertical.svg`); aliases: format-text-direction-vertical-symbolic
- [x] `actions/format-text-lowercase` (`actions/24/format-text-lowercase.svg`); aliases: format-text-lowercase-symbolic
- [x] `actions/format-text-strikethrough` (`actions/24/format-text-strikethrough.svg`); aliases: format-text-strikethrough-symbolic
- [x] `actions/format-text-subscript` (`actions/24/format-text-subscript.svg`); aliases: format-text-subscript-symbolic, gnumeric-subscript, gnumeric-subscript-symbolic
- [x] `actions/format-text-superscript` (`actions/24/format-text-superscript.svg`); aliases: format-text-superscript-symbolic, gnumeric-superscript, gnumeric-superscript-symbolic
- [x] `actions/format-text-symbol` (`actions/24/format-text-symbol.svg`); aliases: format-text-symbol-symbolic, labplot-format-text-symbol, labplot-format-text-symbol-symbolic, math0, math0-symbolic, math7, math7-symbolic, preview_math, preview_math-symbolic, wizard_math, wizard_math-symbolic
- [x] `actions/format-text-underline-squiggle` (`actions/24/format-text-underline-squiggle.svg`); aliases: format-text-underline-squiggle-symbolic
- [x] `actions/format-text-uppercase` (`actions/24/format-text-uppercase.svg`); aliases: format-text-uppercase-symbolic
- [x] `actions/gtk-select-font` (`actions/24/gtk-select-font.svg`); aliases: dialog-text-and-font, dialog-text-and-font-symbolic, font-face, font-face-symbolic, font-select-symbolic, gtk-select-font-symbolic
- [x] `actions/text-field` (`actions/24/text-field.svg`); aliases: text-field-frameless, text-field-frameless-symbolic, text-field-symbolic, tool-text, tool-text-symbolic, tool_text, tool_text-symbolic
- [x] `actions/text-field-framed` (`actions/24/text-field-framed.svg`); aliases: text-field-framed-symbolic
- [x] `actions/text-flow-into-frame` (`actions/24/text-flow-into-frame.svg`); aliases: text-flow-into-frame-symbolic
- [x] `actions/text-frame-link` (`actions/24/text-frame-link.svg`); aliases: text-frame-link-symbolic, tool_references, tool_references-symbolic
- [x] `actions/text-frame-unlink` (`actions/24/text-frame-unlink.svg`); aliases: text-frame-unlink-symbolic
- [x] `actions/text-put-on-path` (`actions/16/text-put-on-path.svg`); aliases: text-put-on-path-symbolic
- [x] `actions/text-remove-from-path` (`actions/16/text-remove-from-path.svg`); aliases: text-remove-from-path-symbolic
- [x] `actions/text-speak` (`actions/24/text-speak.svg`); aliases: text-speak-symbolic
- [x] `actions/text-unflow` (`actions/24/text-unflow.svg`); aliases: text-unflow-symbolic
- [x] `actions/text-unkern` (`actions/16/text-unkern.svg`); aliases: text-unkern-symbolic
- [x] `actions/text-wrap` (`actions/24/text-wrap.svg`); aliases: multirow, multirow-symbolic, text-wrap-symbolic
- [x] `actions/text_horz_kern` (`actions/24/text_horz_kern.svg`); aliases: text_horz_kern-symbolic
- [x] `actions/text_letter_spacing` (`actions/24/text_letter_spacing.svg`); aliases: text_letter_spacing-symbolic
- [x] `actions/text_line_spacing` (`actions/24/text_line_spacing.svg`); aliases: text_line_spacing-symbolic
- [x] `actions/text_remove_kerns` (`actions/24/text_remove_kerns.svg`); aliases: text_remove_kerns-symbolic
- [x] `actions/text_rotation` (`actions/24/text_rotation.svg`); aliases: text_rotation-symbolic
- [x] `actions/text_subscript` (`actions/24/text_subscript.svg`); aliases: text_subscript-symbolic
- [x] `actions/text_superscript` (`actions/24/text_superscript.svg`); aliases: text_superscript-symbolic
- [x] `actions/text_vert_kern` (`actions/24/text_vert_kern.svg`); aliases: text_vert_kern-symbolic
- [x] `actions/text_word_spacing` (`actions/24/text_word_spacing.svg`); aliases: text_word_spacing-symbolic
- [x] `actions/tools-check-spelling` (`actions/24/tools-check-spelling.svg`); aliases: tools-check-spelling-symbolic
- [x] `actions/typewriter` (`actions/24/typewriter.svg`); aliases: typewriter-symbolic

## D08: Editing and inserting

- [x] `actions/edit-bomb` (`actions/24/edit-bomb.svg`); aliases: edit-bomb-symbolic
- [x] `actions/edit-clear-locationbar-ltr` (`actions/24/edit-clear-locationbar-ltr.svg`); aliases: edit-clear-locationbar-ltr-symbolic
- [x] `actions/edit-clone` (`actions/24/edit-clone.svg`); aliases: edit-clone-symbolic, entry-clone, entry-clone-symbolic, umbrello_diagram_entityrelationship, umbrello_diagram_entityrelationship-symbolic
- [x] `actions/edit-clone-unlink` (`actions/24/edit-clone-unlink.svg`); aliases: edit-clone-unlink-symbolic
- [x] `actions/edit-copy-path` (`actions/24/edit-copy-path.svg`); aliases: edit-copy-path-symbolic
- [x] `actions/edit-delete-shred` (`actions/32/edit-delete-shred.svg`); aliases: edit-delete-shred-symbolic
- [x] `actions/edit-group` (`actions/24/edit-group.svg`); aliases: edit-group-symbolic
- [x] `actions/edit-guides` (`actions/24/edit-guides.svg`); aliases: edit-guides-symbolic, interface, interface-symbolic
- [x] `actions/edit-image-face-add` (`actions/24/edit-image-face-add.svg`); aliases: edit-image-face-add-symbolic
- [x] `actions/edit-image-face-detect` (`actions/24/edit-image-face-detect.svg`); aliases: edit-image-face-detect-symbolic
- [x] `actions/edit-image-face-recognize` (`actions/24/edit-image-face-recognize.svg`); aliases: edit-image-face-recognize-symbolic
- [x] `actions/edit-image-face-show` (`actions/24/edit-image-face-show.svg`); aliases: edit-image-face-show-symbolic, tag-people, tag-people-symbolic
- [x] `actions/edit-line-width` (`actions/24/edit-line-width.svg`); aliases: edit-line-width-symbolic
- [x] `actions/edit-node` (`actions/24/edit-node.svg`); aliases: edit-node-symbolic, editpath, editpath-symbolic, tool-node-editor, tool-node-editor-symbolic
- [x] `actions/edit-opacity` (`actions/24/edit-opacity.svg`); aliases: edit-opacity-symbolic
- [x] `actions/edit-paste-style` (`actions/16/edit-paste-style.svg`); aliases: edit-paste-style-symbolic
- [x] `actions/edit-select-all-layers` (`actions/16/edit-select-all-layers.svg`); aliases: edit-select-all-layers-symbolic
- [x] `actions/edit-select-original` (`actions/16/edit-select-original.svg`); aliases: edit-select-original-symbolic
- [x] `actions/edit-table-cell-merge` (`actions/24/edit-table-cell-merge.svg`); aliases: edit-table-cell-merge-symbolic, insertcell, insertcell-symbolic
- [x] `actions/edit-table-cell-split` (`actions/24/edit-table-cell-split.svg`); aliases: edit-table-cell-split-symbolic, gnumeric-cells-split, gnumeric-cells-split-symbolic
- [x] `actions/edit-table-delete-column` (`actions/24/edit-table-delete-column.svg`); aliases: edit-table-delete-column-symbolic, gnumeric-column-delete, gnumeric-column-delete-symbolic
- [x] `actions/edit-table-delete-row` (`actions/24/edit-table-delete-row.svg`); aliases: delete-table-row, delete-table-row-symbolic, edit-table-delete-row-symbolic, gnumeric-row-delete, gnumeric-row-delete-symbolic, removecell, removecell-symbolic
- [x] `actions/edit-table-insert-column-left` (`actions/24/edit-table-insert-column-left.svg`); aliases: edit-table-insert-column-left-symbolic
- [x] `actions/edit-table-insert-column-right` (`actions/24/edit-table-insert-column-right.svg`); aliases: edit-table-insert-column-right-symbolic, gnumeric-column-add, gnumeric-column-add-symbolic
- [x] `actions/edit-table-insert-row-above` (`actions/24/edit-table-insert-row-above.svg`); aliases: edit-table-insert-row-above-symbolic, gnumeric-row-add, gnumeric-row-add-symbolic, insert-table-row, insert-table-row-symbolic
- [x] `actions/edit-table-insert-row-below` (`actions/24/edit-table-insert-row-below.svg`); aliases: edit-table-insert-row-below-symbolic
- [x] `actions/edit-table-insert-row-under` (`actions/24/edit-table-insert-row-under.svg`); aliases: edit-table-insert-row-under-symbolic
- [x] `actions/edit-text-frame-update` (`actions/24/edit-text-frame-update.svg`); aliases: edit-text-frame-update-symbolic
- [x] `actions/entry-new` (`actions/24/entry-new.svg`); aliases: entry-new-symbolic
- [x] `actions/insert-button` (`actions/24/insert-button.svg`); aliases: insert-button-symbolic
- [x] `actions/insert-endnote` (`actions/24/insert-endnote.svg`); aliases: insert-endnote-symbolic
- [x] `actions/insert-footnote` (`actions/24/insert-footnote.svg`); aliases: insert-footnote-symbolic
- [x] `actions/insert-horizontal-rule` (`actions/24/insert-horizontal-rule.svg`); aliases: insert-horizontal-rule-symbolic
- [x] `actions/insert-image` (`actions/24/insert-image.svg`); aliases: insert-image-symbolic
- [x] `actions/insert-link` (`actions/24/insert-link.svg`); aliases: gnumeric-link-add, gnumeric-link-add-symbolic, insert-link-symbolic
- [x] `actions/insert-math-expression` (`actions/24/insert-math-expression.svg`); aliases: displaymathmode, displaymathmode-symbolic, insert-math-expression-symbolic, mathmode, mathmode-symbolic
- [x] `actions/insert-more-mark` (`actions/24/insert-more-mark.svg`); aliases: insert-more-mark-symbolic
- [x] `actions/insert-page-break` (`actions/24/insert-page-break.svg`); aliases: insert-page-break-symbolic
- [x] `actions/insert-table` (`actions/24/insert-table.svg`); aliases: insert-table-symbolic, labplot-spreadsheet-new, labplot-spreadsheet-new-symbolic, spreadsheetshape, spreadsheetshape-symbolic
- [x] `actions/insert-table-of-contents` (`actions/24/insert-table-of-contents.svg`); aliases: insert-table-of-contents-symbolic
- [x] `actions/insert-text` (`actions/24/insert-text.svg`); aliases: insert-text-symbolic, kdenlive-add-text-clip, kdenlive-add-text-clip-symbolic
- [x] `actions/insert-text-frame` (`actions/24/insert-text-frame.svg`); aliases: insert-text-frame-symbolic
- [x] `actions/insertcellcopy` (`actions/16/insertcellcopy.svg`); aliases: insertcellcopy-symbolic
- [x] `actions/key-enter` (`actions/24/key-enter.svg`); aliases: key-enter-symbolic
- [x] `actions/newline` (`actions/24/newline.svg`); aliases: newline-symbolic, smartnewline, smartnewline-symbolic
- [x] `actions/password-copy` (`actions/24/password-copy.svg`); aliases: password-copy-symbolic
- [x] `actions/special_paste` (`actions/24/special_paste.svg`); aliases: special_paste-symbolic
- [x] `actions/symbols` (`actions/16/symbols.svg`); aliases: symbols-symbolic
- [x] `actions/username-copy` (`actions/24/username-copy.svg`); aliases: username-copy-symbolic
- [x] `actions/xml-element-new` (`actions/24/xml-element-new.svg`); aliases: xml-element-new-symbolic
- [x] `actions/xml-node-delete` (`actions/24/xml-node-delete.svg`); aliases: xml-node-delete-symbolic
- [x] `actions/xml-node-duplicate` (`actions/24/xml-node-duplicate.svg`); aliases: xml-node-duplicate-symbolic
- [x] `actions/xml-text-new` (`actions/24/xml-text-new.svg`); aliases: xml-text-new-symbolic

## D09: Windows, session, system and notifications

- [x] `actions/fingerprint` (`actions/24/fingerprint.svg`); aliases: fingerprint-symbolic
- [x] `actions/flashlight-off` (`actions/32/flashlight-off.svg`); aliases: flashlight-off-symbolic
- [x] `actions/flashlight-on` (`actions/32/flashlight-on.svg`); aliases: flashlight-on-symbolic
- [x] `actions/help-donate-brl` (`actions/16/help-donate-brl.svg`); aliases: help-donate-brl-symbolic
- [x] `actions/help-donate-chf` (`actions/16/help-donate-chf.svg`); aliases: help-donate-chf-symbolic
- [x] `actions/help-donate-eur` (`actions/16/help-donate-eur.svg`); aliases: help-donate-eur-symbolic
- [x] `actions/help-donate-gbp` (`actions/16/help-donate-gbp.svg`); aliases: help-donate-gbp-symbolic
- [x] `actions/help-donate-inr` (`actions/16/help-donate-inr.svg`); aliases: help-donate-inr-symbolic
- [x] `actions/help-donate-jpy` (`actions/16/help-donate-jpy.svg`); aliases: help-donate-cny, help-donate-cny-symbolic, help-donate-jpy-symbolic
- [x] `actions/help-donate-pln` (`actions/16/help-donate-pln.svg`); aliases: help-donate-pln-symbolic
- [x] `actions/help-donate-rub` (`actions/16/help-donate-rub.svg`); aliases: help-donate-rub-symbolic
- [x] `actions/help-donate-sek` (`actions/16/help-donate-sek.svg`); aliases: help-donate-sek-symbolic
- [x] `actions/help-donate-try` (`actions/16/help-donate-try.svg`); aliases: help-donate-try-symbolic
- [x] `actions/help-donate-uah` (`actions/16/help-donate-uah.svg`); aliases: help-donate-uah-symbolic
- [x] `actions/help-donate-usd` (`actions/16/help-donate-usd.svg`); aliases: help-donate-ars, help-donate-ars-symbolic, help-donate-aud, help-donate-aud-symbolic, help-donate-cad, help-donate-cad-symbolic, help-donate-mxn, help-donate-mxn-symbolic, help-donate-usd-symbolic
- [x] `actions/input-keyboard-virtual-hide` (`actions/24/input-keyboard-virtual-hide.svg`); aliases: input-keyboard-virtual-hide-symbolic
- [x] `actions/input-keyboard-virtual-show` (`actions/24/input-keyboard-virtual-show.svg`); aliases: input-keyboard-virtual-show-symbolic
- [x] `actions/input-mouse-click-left` (`actions/24/input-mouse-click-left.svg`); aliases: input-mouse-click-left-symbolic
- [x] `actions/input-mouse-click-middle` (`actions/24/input-mouse-click-middle.svg`); aliases: input-mouse-click-middle-symbolic
- [x] `actions/input-mouse-click-right` (`actions/24/input-mouse-click-right.svg`); aliases: input-mouse-click-right-symbolic
- [x] `actions/mobile-close-app` (`actions/12/mobile-close-app.svg`)
- [x] `actions/mobile-task-switcher` (`actions/12/mobile-task-switcher.svg`)
- [x] `actions/notification-empty` (`actions/24/notification-empty.svg`)
- [x] `actions/notification-progress-active` (`actions/24/notification-progress-active.svg`)
- [x] `actions/notification-progress-inactive` (`actions/24/notification-progress-inactive.svg`)
- [x] `actions/notifications-disabled` (`actions/24/notifications-disabled.svg`); aliases: notifications-disabled-symbolic
- [x] `actions/run-build-clean` (`actions/24/run-build-clean.svg`); aliases: run-build-clean-symbolic, run-clean, run-clean-symbolic
- [x] `actions/run-build-configure` (`actions/24/run-build-configure.svg`); aliases: run-build-configure-symbolic
- [x] `actions/run-build-file` (`actions/24/run-build-file.svg`); aliases: run-build-file-symbolic
- [x] `actions/run-build-install` (`actions/24/run-build-install.svg`); aliases: run-build-install-symbolic, run-install, run-install-symbolic
- [x] `actions/run-build-install-root` (`actions/24/run-build-install-root.svg`); aliases: run-build-install-root-symbolic
- [x] `actions/run-build-prune` (`actions/24/run-build-prune.svg`); aliases: run-build-prune-symbolic
- [x] `actions/show-background` (`actions/16/show-background.svg`)
- [x] `actions/show-offline` (`actions/24/show-offline.svg`); aliases: meeting-attending-tentative, meeting-attending-tentative-symbolic, show-offline-symbolic
- [x] `actions/system-log-out-rtl` (`actions/32/system-log-out-rtl.svg`); aliases: system-log-out-rtl-symbolic
- [x] `actions/system-reboot-update` (`actions/32/system-reboot-update.svg`); aliases: system-reboot-update-symbolic
- [x] `actions/system-shutdown-update` (`actions/32/system-shutdown-update.svg`); aliases: system-shutdown-update-symbolic
- [x] `actions/system-user-list` (`actions/32/system-user-list.svg`)
- [x] `actions/system-user-prompt` (`actions/32/system-user-prompt.svg`)
- [x] `actions/task-new` (`actions/24/task-new.svg`); aliases: task-new-symbolic, view-task-add, view-task-add-symbolic
- [x] `actions/transport-mode-flight` (`actions/24/transport-mode-flight.svg`)
- [x] `actions/user-group-delete` (`actions/24/user-group-delete.svg`); aliases: user-group-delete-symbolic
- [x] `actions/user-group-properties` (`actions/24/user-group-properties.svg`); aliases: user-group-properties-symbolic, user-properties, user-properties-symbolic
- [x] `actions/user-others` (`actions/24/user-others.svg`); aliases: user-others-symbolic
- [x] `actions/virtual-desktops` (`actions/24/virtual-desktops.svg`); aliases: virtual-desktops-symbolic
- [x] `actions/wallet-closed` (`actions/24/wallet-closed.svg`); aliases: wallet-closed-symbolic
- [x] `actions/wallet-open` (`actions/24/wallet-open.svg`); aliases: wallet-open-symbolic
- [x] `actions/widget-alternatives` (`actions/24/widget-alternatives.svg`); aliases: widget-alternatives-symbolic
- [x] `actions/window-focus` (`actions/24/window-focus.svg`)
- [x] `actions/window-list` (`actions/32/window-list.svg`)
- [x] `actions/window-minimize-pip` (`actions/24/window-minimize-pip.svg`)
- [x] `actions/window-next` (`actions/16/window-next.svg`); aliases: window-next-symbolic
- [x] `actions/window-previous` (`actions/16/window-previous.svg`); aliases: window-previous-symbolic
- [x] `actions/window-restore` (`actions/24/window-restore.svg`); aliases: window-restore-symbolic
- [x] `actions/window-restore-pip` (`actions/24/window-restore-pip.svg`)
- [x] `actions/window-unpin` (`actions/24/window-unpin.svg`); aliases: window-unpin-symbolic

## D10: Calendar, contacts and PIM

- [x] `actions/akonadiconsole` (`actions/24/akonadiconsole.svg`); aliases: akonadiconsole-symbolic
- [x] `actions/feed-subscribe` (`actions/24/feed-subscribe.svg`); aliases: feed-subscribe-symbolic
- [x] `actions/journal-new` (`actions/24/journal-new.svg`); aliases: journal-new-symbolic
- [x] `actions/kontact-import-wizard` (`actions/24/kontact-import-wizard.svg`); aliases: kontact-import-wizard-symbolic
- [x] `actions/meeting-participant-no-response` (`actions/24/meeting-participant-no-response.svg`); aliases: meeting-participant-no-response-symbolic
- [x] `actions/meeting-participant-request-response` (`actions/24/meeting-participant-request-response.svg`); aliases: meeting-participant-request-response-symbolic
- [x] `actions/milestone` (`actions/24/milestone.svg`); aliases: milestone-symbolic
- [x] `actions/news-subscribe` (`actions/24/news-subscribe.svg`); aliases: news-subscribe-symbolic, view-pim-news, view-pim-news-symbolic
- [x] `actions/news-unsubscribe` (`actions/24/news-unsubscribe.svg`); aliases: news-unsubscribe-symbolic
- [x] `actions/resource-calendar-child` (`actions/24/resource-calendar-child.svg`); aliases: resource-calendar-child-symbolic
- [x] `actions/resource-calendar-child-insert` (`actions/24/resource-calendar-child-insert.svg`); aliases: resource-calendar-child-insert-symbolic
- [x] `actions/resource-calendar-insert` (`actions/24/resource-calendar-insert.svg`); aliases: resource-calendar-insert-symbolic
- [x] `actions/rss` (`actions/24/rss.svg`); aliases: rss-symbolic
- [x] `actions/view-calendar` (`actions/24/view-calendar.svg`); aliases: filename-year-amarok, filename-year-amarok-symbolic, go-jump-today, go-jump-today-symbolic, knotes_date, knotes_date-symbolic, tag-events, tag-events-symbolic, view-calendar-day, view-calendar-day-symbolic, view-calendar-symbolic, view-media-recent, view-media-recent-symbolic, view-pim-calendar, view-pim-calendar-symbolic, view-resource-calendar, view-resource-calendar-symbolic, view-tasks-today-symbolic
- [x] `actions/view-calendar-agenda` (`actions/24/view-calendar-agenda.svg`); aliases: view-calendar-agenda-symbolic
- [x] `actions/view-calendar-birthday` (`actions/24/view-calendar-birthday.svg`); aliases: view-calendar-birthday-symbolic
- [x] `actions/view-calendar-journal` (`actions/24/view-calendar-journal.svg`); aliases: view-calendar-journal-symbolic, view-pim-journal, view-pim-journal-symbolic
- [x] `actions/view-calendar-list` (`actions/24/view-calendar-list.svg`); aliases: view-calendar-list-symbolic
- [x] `actions/view-calendar-month` (`actions/24/view-calendar-month.svg`); aliases: view-calendar-month-symbolic
- [x] `actions/view-calendar-special-occasion` (`actions/24/view-calendar-special-occasion.svg`); aliases: view-calendar-special-occasion-symbolic
- [x] `actions/view-calendar-tasks` (`actions/24/view-calendar-tasks.svg`); aliases: view-calendar-tasks-symbolic, apps/korg-todo-symbolic
- [x] `actions/view-calendar-time-spent` (`actions/24/view-calendar-time-spent.svg`); aliases: view-calendar-time-spent-symbolic
- [x] `actions/view-calendar-timeline` (`actions/24/view-calendar-timeline.svg`); aliases: filename-last-played, filename-last-played-symbolic, umbrello_diagram_sequence, umbrello_diagram_sequence-symbolic, view-calendar-timeline-symbolic, view-time-schedule, view-time-schedule-symbolic
- [x] `actions/view-calendar-upcoming-days` (`actions/24/view-calendar-upcoming-days.svg`); aliases: view-calendar-upcoming-days-symbolic
- [x] `actions/view-calendar-upcoming-events` (`actions/24/view-calendar-upcoming-events.svg`); aliases: upcomingevents-amarok, upcomingevents-amarok-symbolic, view-calendar-upcoming-events-symbolic
- [x] `actions/view-calendar-wedding-anniversary` (`actions/24/view-calendar-wedding-anniversary.svg`); aliases: view-calendar-wedding-anniversary-symbolic
- [x] `actions/view-calendar-week` (`actions/24/view-calendar-week.svg`); aliases: view-calendar-week-symbolic, view-calendar-workweek, view-calendar-workweek-symbolic, view-tasks-week-symbolic
- [x] `actions/view-calendar-whatsnext` (`actions/24/view-calendar-whatsnext.svg`); aliases: view-calendar-whatsnext-symbolic
- [x] `actions/view-pim-notes` (`actions/24/view-pim-notes.svg`); aliases: note, note-symbolic, step_object_Note, step_object_Note-symbolic, view-pim-notes-symbolic
- [x] `actions/view-pim-tasks-pending` (`actions/24/view-pim-tasks-pending.svg`); aliases: view-pim-tasks-pending-symbolic
- [x] `actions/view-task` (`actions/24/view-task.svg`); aliases: view-pim-tasks, view-pim-tasks-symbolic, view-task-symbolic
- [x] `actions/view-task-child` (`actions/24/view-task-child.svg`); aliases: view-task-child-add, view-task-child-add-symbolic, view-task-child-symbolic
- [x] `actions/view-time-schedule-baselined` (`actions/24/view-time-schedule-baselined.svg`); aliases: view-time-schedule-baselined-symbolic
- [x] `actions/view-time-schedule-baselined-add` (`actions/24/view-time-schedule-baselined-add.svg`); aliases: view-time-schedule-baselined-add-symbolic
- [x] `actions/view-time-schedule-baselined-remove` (`actions/24/view-time-schedule-baselined-remove.svg`); aliases: view-time-schedule-baselined-remove-symbolic
- [x] `actions/view-time-schedule-calculus` (`actions/24/view-time-schedule-calculus.svg`); aliases: view-time-schedule-calculus-symbolic
- [x] `actions/view-time-schedule-child-insert` (`actions/24/view-time-schedule-child-insert.svg`); aliases: view-time-schedule-child-insert-symbolic
- [x] `actions/view-time-schedule-edit` (`actions/24/view-time-schedule-edit.svg`); aliases: view-time-schedule-edit-symbolic
- [x] `actions/view-time-schedule-insert` (`actions/24/view-time-schedule-insert.svg`); aliases: view-time-schedule-insert-symbolic

## D11: File types (1 of 4)

- [x] `mimetypes/android-package-archive` (`mimetypes/64/android-package-archive.svg`); aliases: application-vnd.android.package-archive
- [x] `mimetypes/apple-vnd.apple.pkpasses` (`mimetypes/32/apple-vnd.apple.pkpasses.svg`)
- [x] `mimetypes/application-atom+xml` (`mimetypes/64/application-atom+xml.svg`); aliases: application-rss+xml, text-x-opml, text-x-opml+xml
- [x] `mimetypes/application-dicom` (`mimetypes/64/application-dicom.svg`)
- [x] `mimetypes/application-epub+zip` (`mimetypes/64/application-epub+zip.svg`); aliases: application-x-troff-man, audiobook, text-troff
- [x] `mimetypes/application-illustrator` (`mimetypes/64/application-illustrator.svg`)
- [x] `mimetypes/application-msonenote` (`mimetypes/64/application-msonenote.svg`)
- [x] `mimetypes/application-msoutlook` (`mimetypes/64/application-msoutlook.svg`)
- [x] `mimetypes/application-msword-template` (`mimetypes/64/application-msword-template.svg`); aliases: application-vnd.ms-word.template.macroenabled.12, application-wps-office.dot, application-wps-office.dotx
- [x] `mimetypes/application-ogg` (`mimetypes/64/application-ogg.svg`); aliases: audio-ogg, audio-x-flac+ogg, audio-x-speex+ogg, audio-x-vorbis+ogg
- [x] `mimetypes/application-pgp-encrypted` (`mimetypes/64/application-pgp-encrypted.svg`); aliases: encrypted
- [x] `mimetypes/application-toml` (`mimetypes/64/application-toml.svg`)
- [x] `mimetypes/application-vnd.android.app-bundle` (`mimetypes/64/application-vnd.android.app-bundle.svg`)
- [x] `mimetypes/application-vnd.apple.pkpass` (`mimetypes/64/application-vnd.apple.pkpass.svg`)
- [x] `mimetypes/application-vnd.apple.pkpasses` (`mimetypes/64/application-vnd.apple.pkpasses.svg`)
- [x] `mimetypes/application-vnd.flatpak.ref` (`mimetypes/64/application-vnd.flatpak.ref.svg`)
- [x] `mimetypes/application-vnd.ms-access` (`mimetypes/64/application-vnd.ms-access.svg`)
- [x] `mimetypes/application-vnd.ms-excel.addin.macroenabled.12` (`mimetypes/64/application-vnd.ms-excel.addin.macroenabled.12.svg`); aliases: application-vnd.ms-excel, application-vnd.ms-excel.sheet.binary.macroenabled.12, application-vnd.ms-excel.sheet.macroenabled.12, application-vnd.openxmlformats-officedocument.spreadsheetml.sheet, application-wps-office.xls, application-wps-office.xlsx
- [x] `mimetypes/application-vnd.ms-excel.template.macroenabled.12` (`mimetypes/64/application-vnd.ms-excel.template.macroenabled.12.svg`); aliases: application-wps-office.xlt, application-wps-office.xltx
- [x] `mimetypes/application-vnd.ms-infopath` (`mimetypes/64/application-vnd.ms-infopath.svg`)
- [x] `mimetypes/application-vnd.ms-powerpoint.addin.macroenabled.12` (`mimetypes/64/application-vnd.ms-powerpoint.addin.macroenabled.12.svg`); aliases: application-vnd.ms-powerpoint, application-vnd.ms-powerpoint.presentation.macroenabled.12, application-vnd.ms-powerpoint.slide.macroenabled.12, application-vnd.ms-powerpoint.slideshow.macroenabled.12, application-wps-office.ppt, application-wps-office.pptx
- [x] `mimetypes/application-vnd.ms-powerpoint.template.macroenabled.12` (`mimetypes/64/application-vnd.ms-powerpoint.template.macroenabled.12.svg`); aliases: application-wps-office.pot, application-wps-office.potx
- [x] `mimetypes/application-vnd.ms-publisher` (`mimetypes/64/application-vnd.ms-publisher.svg`); aliases: application-vnd.scribus, vnd.ms-publisher
- [x] `mimetypes/application-vnd.nokia.xml.qt.resource` (`mimetypes/64/application-vnd.nokia.xml.qt.resource.svg`)
- [x] `mimetypes/application-vnd.oasis.opendocument.chart` (`mimetypes/64/application-vnd.oasis.opendocument.chart.svg`)
- [x] `mimetypes/application-vnd.oasis.opendocument.formula` (`mimetypes/64/application-vnd.oasis.opendocument.formula.svg`); aliases: application-mathml+xml, application-vnd.stardivision.math, application-vnd.sun.xml.math, application-x-kformula, libreoffice-formula, libreoffice-oasis-formula
- [x] `mimetypes/application-vnd.oasis.opendocument.formula-template` (`mimetypes/64/application-vnd.oasis.opendocument.formula-template.svg`); aliases: application-vnd.oasis.opendocument.draw.template, application-vnd.oasis.opendocument.drawing.template, application-vnd.sun.xml.draw.template, libreoffice-drawing-template, libreoffice-oasis-drawing-template
- [x] `mimetypes/application-vnd.oasis.opendocument.presentation-template` (`mimetypes/64/application-vnd.oasis.opendocument.presentation-template.svg`); aliases: application-vnd.sun.xml.impress.template, libreoffice-oasis-presentation-template, libreoffice-presentation-template
- [x] `mimetypes/application-vnd.oasis.opendocument.spreadsheet-template` (`mimetypes/64/application-vnd.oasis.opendocument.spreadsheet-template.svg`); aliases: application-vnd.sun.xml.calc.template, application-x-siag, libreoffice-oasis-spreadsheet-template, libreoffice-spreadsheet-template
- [x] `mimetypes/application-vnd.oasis.opendocument.text-template` (`mimetypes/64/application-vnd.oasis.opendocument.text-template.svg`); aliases: application-vnd.sun.xml.writer.template, libreoffice-oasis-text-template, libreoffice-text-template
- [x] `mimetypes/application-vnd.oasis.opendocument.web-template` (`mimetypes/64/application-vnd.oasis.opendocument.web-template.svg`); aliases: libreoffice-oasis-web-template
- [x] `mimetypes/application-vnd.snap` (`mimetypes/64/application-vnd.snap.svg`)
- [x] `mimetypes/application-vnd.visio` (`mimetypes/64/application-vnd.visio.svg`)
- [x] `mimetypes/application-x-apple-diskimage` (`mimetypes/64/application-x-apple-diskimage.svg`); aliases: application-vnd.nintendo.snes.rom, application-x-gameboy-rom, application-x-gamecube-rom, application-x-gba-rom, application-x-n64-rom, application-x-nes-rom, application-x-nintendo-ds-rom
- [x] `mimetypes/application-x-ar` (`mimetypes/64/application-x-ar.svg`)
- [x] `mimetypes/application-x-audacity-project` (`mimetypes/64/application-x-audacity-project.svg`); aliases: application-x-audacity-project+sqlite3
- [x] `mimetypes/application-x-blender` (`mimetypes/64/application-x-blender.svg`)
- [x] `mimetypes/application-x-bzdvi` (`mimetypes/64/application-x-bzdvi.svg`); aliases: viewdvi
- [x] `mimetypes/application-x-cda` (`mimetypes/64/application-x-cda.svg`); aliases: text-xmcd

## D12: File types (2 of 4)

- [x] `mimetypes/application-x-chm` (`mimetypes/64/application-x-chm.svg`)
- [x] `mimetypes/application-x-designer` (`mimetypes/64/application-x-designer.svg`)
- [x] `mimetypes/application-x-desktop` (`mimetypes/64/application-x-desktop.svg`)
- [x] `mimetypes/application-x-fictionbook+xml` (`mimetypes/64/application-x-fictionbook+xml.svg`); aliases: application-x-zip-compressed-fb2
- [x] `mimetypes/application-x-font-afm` (`mimetypes/64/application-x-font-afm.svg`)
- [x] `mimetypes/application-x-font-bdf` (`mimetypes/64/application-x-font-bdf.svg`); aliases: application-x-font-pcf, application-x-font-snf, application-x-font-ttx
- [x] `mimetypes/application-x-font-otf` (`mimetypes/64/application-x-font-otf.svg`); aliases: font-otf
- [x] `mimetypes/application-x-font-ttf` (`mimetypes/64/application-x-font-ttf.svg`); aliases: font-ttf, fonts-package
- [x] `mimetypes/application-x-font-type1` (`mimetypes/64/application-x-font-type1.svg`)
- [x] `mimetypes/application-x-gdscript` (`mimetypes/64/application-x-gdscript.svg`)
- [x] `mimetypes/application-x-gettext-translation` (`mimetypes/64/application-x-gettext-translation.svg`)
- [x] `mimetypes/application-x-godot-project` (`mimetypes/64/application-x-godot-project.svg`)
- [x] `mimetypes/application-x-godot-resource` (`mimetypes/64/application-x-godot-resource.svg`)
- [x] `mimetypes/application-x-godot-scene` (`mimetypes/64/application-x-godot-scene.svg`)
- [x] `mimetypes/application-x-godot-shader` (`mimetypes/64/application-x-godot-shader.svg`)
- [x] `mimetypes/application-x-gzpostscript` (`mimetypes/64/application-x-gzpostscript.svg`)
- [x] `mimetypes/application-x-java` (`mimetypes/64/application-x-java.svg`); aliases: application-x-java-applet, text-x-java, text-x-java-source
- [x] `mimetypes/application-x-java-archive` (`mimetypes/64/application-x-java-archive.svg`); aliases: application-x-jar
- [x] `mimetypes/application-x-kdenlive` (`mimetypes/64/application-x-kdenlive.svg`)
- [x] `mimetypes/application-x-kdenlivetitle` (`mimetypes/64/application-x-kdenlivetitle.svg`)
- [x] `mimetypes/application-x-kexi-connectiondata` (`mimetypes/64/application-x-kexi-connectiondata.svg`)
- [x] `mimetypes/application-x-kexiproject-shortcut` (`mimetypes/64/application-x-kexiproject-shortcut.svg`)
- [x] `mimetypes/application-x-kmymoney` (`mimetypes/64/application-x-kmymoney.svg`)
- [x] `mimetypes/application-x-kplato` (`mimetypes/64/application-x-kplato.svg`)
- [x] `mimetypes/application-x-krita` (`mimetypes/64/application-x-krita.svg`); aliases: image-x-krita
- [x] `mimetypes/application-x-kvtml` (`mimetypes/64/application-x-kvtml.svg`)
- [x] `mimetypes/application-x-labplot2` (`mimetypes/64/application-x-labplot2.svg`)
- [x] `mimetypes/application-x-lyx` (`mimetypes/64/application-x-lyx.svg`)
- [x] `mimetypes/application-x-lzop` (`mimetypes/64/application-x-lzop.svg`)
- [x] `mimetypes/application-x-m4` (`mimetypes/64/application-x-m4.svg`); aliases: text-x-makefile
- [x] `mimetypes/application-x-macbinary` (`mimetypes/64/application-x-macbinary.svg`); aliases: application-mac-binhex40
- [x] `mimetypes/application-x-marble` (`mimetypes/64/application-x-marble.svg`)
- [x] `mimetypes/application-x-openvpn-profile` (`mimetypes/64/application-x-openvpn-profile.svg`); aliases: application-x-cisco-vpn-settings
- [x] `mimetypes/application-x-partial-download` (`mimetypes/64/application-x-partial-download.svg`)
- [x] `mimetypes/application-x-php` (`mimetypes/64/application-x-php.svg`)
- [x] `mimetypes/application-x-plasma` (`mimetypes/64/application-x-plasma.svg`)
- [x] `mimetypes/application-x-python-bytecode` (`mimetypes/64/application-x-python-bytecode.svg`)
- [x] `mimetypes/application-x-rdata` (`mimetypes/64/application-x-rdata.svg`)
- [x] `mimetypes/application-x-root` (`mimetypes/64/application-x-root.svg`)

## D13: File types (3 of 4)

- [x] `mimetypes/application-x-shockwave-flash` (`mimetypes/64/application-x-shockwave-flash.svg`); aliases: application-x-flash-video, video-x-flv
- [x] `mimetypes/application-x-skg` (`mimetypes/64/application-x-skg.svg`)
- [x] `mimetypes/application-x-skgc` (`mimetypes/64/application-x-skgc.svg`)
- [x] `mimetypes/application-x-smb-workgroup` (`mimetypes/64/application-x-smb-workgroup.svg`); aliases: virtualbox-vhd
- [x] `mimetypes/application-x-srt` (`mimetypes/64/application-x-srt.svg`); aliases: application-x-sami, application-x-srtrip, application-x-subrip, text-vtt, text-x-microdvd, text-x-mpsub, text-x-ssa, text-x-subviewer
- [x] `mimetypes/application-x-wmf` (`mimetypes/64/application-x-wmf.svg`); aliases: application-x-sif, image-x-emf, image-x-wmf
- [x] `mimetypes/application-x-xliff` (`mimetypes/64/application-x-xliff.svg`); aliases: text-vnd.trolltech.linguist, text-x-gettext-translation
- [x] `mimetypes/application-xmind` (`mimetypes/64/application-xmind.svg`)
- [x] `mimetypes/audio-midi` (`mimetypes/64/audio-midi.svg`); aliases: audio-prs.sid
- [x] `mimetypes/audio-x-flac` (`mimetypes/64/audio-x-flac.svg`); aliases: audio-flac
- [x] `mimetypes/audio-x-mpeg` (`mimetypes/64/audio-x-mpeg.svg`); aliases: audio-mp2, audio-mp3, audio-mp4, audio-mpeg, audio-x-mp2
- [x] `mimetypes/audio-x-wav` (`mimetypes/64/audio-x-wav.svg`); aliases: audio-vnd.wave, audio-x-adpcm
- [x] `mimetypes/image-bmp` (`mimetypes/64/image-bmp.svg`); aliases: image-x-portable-bitmap, image-x-win-bitmap, image-x-win-bmp
- [x] `mimetypes/image-svg+xml-compressed` (`mimetypes/64/image-svg+xml-compressed.svg`)
- [x] `mimetypes/image-vnd.dgn` (`mimetypes/64/image-vnd.dgn.svg`)
- [x] `mimetypes/image-vnd.djvu` (`mimetypes/64/image-vnd.djvu.svg`)
- [x] `mimetypes/image-vnd.dwg` (`mimetypes/64/image-vnd.dwg.svg`)
- [x] `mimetypes/image-x-adobe-dng` (`mimetypes/64/image-x-adobe-dng.svg`)
- [x] `mimetypes/image-x-ico` (`mimetypes/64/image-x-ico.svg`); aliases: image-ico, image-vnd.microsoft.icon, image-x-icon
- [x] `mimetypes/image-x-psd` (`mimetypes/64/image-x-psd.svg`); aliases: image-x-psdimage-x-psd
- [x] `mimetypes/image-x-tga` (`mimetypes/64/image-x-tga.svg`)
- [x] `mimetypes/image-x-vnd.trolltech.qpicture` (`mimetypes/64/image-x-vnd.trolltech.qpicture.svg`)
- [x] `mimetypes/image-x-xcf` (`mimetypes/64/image-x-xcf.svg`); aliases: image-x-compressed-xcf
- [x] `mimetypes/message-news` (`mimetypes/64/message-news.svg`)
- [x] `mimetypes/message-partial` (`mimetypes/64/message-partial.svg`)
- [x] `mimetypes/message-rfc822` (`mimetypes/64/message-rfc822.svg`); aliases: application-vnd.stardivision.mail, message, message-x-gnu-rmail
- [x] `mimetypes/text-csv` (`mimetypes/64/text-csv.svg`)
- [x] `mimetypes/text-dockerfile` (`mimetypes/64/text-dockerfile.svg`)
- [x] `mimetypes/text-fortran` (`mimetypes/32/text-fortran.svg`); aliases: text-x-fortran
- [x] `mimetypes/text-rtf` (`mimetypes/64/text-rtf.svg`); aliases: application-rtf, text-enriched, text-rdf
- [x] `mimetypes/text-rust` (`mimetypes/64/text-rust.svg`); aliases: text-x-rust
- [x] `mimetypes/text-vnd.abc` (`mimetypes/64/text-vnd.abc.svg`)
- [x] `mimetypes/text-vnd.typst` (`mimetypes/64/text-vnd.typst.svg`)
- [x] `mimetypes/text-wiki` (`mimetypes/64/text-wiki.svg`)
- [x] `mimetypes/text-x-adasrc` (`mimetypes/64/text-x-adasrc.svg`)
- [x] `mimetypes/text-x-authors` (`mimetypes/64/text-x-authors.svg`); aliases: text-x-copying, text-x-credits
- [x] `mimetypes/text-x-changelog` (`mimetypes/64/text-x-changelog.svg`)
- [x] `mimetypes/text-x-cmake` (`mimetypes/64/text-x-cmake.svg`)
- [x] `mimetypes/text-x-go` (`mimetypes/64/text-x-go.svg`)

## D14: File types (4 of 4)

- [x] `mimetypes/text-x-haskell` (`mimetypes/64/text-x-haskell.svg`)
- [x] `mimetypes/text-x-hex` (`mimetypes/64/text-x-hex.svg`)
- [x] `mimetypes/text-x-install` (`mimetypes/64/text-x-install.svg`)
- [x] `mimetypes/text-x-kotlin` (`mimetypes/64/text-x-kotlin.svg`)
- [x] `mimetypes/text-x-lua` (`mimetypes/64/text-x-lua.svg`)
- [x] `mimetypes/text-x-markdown` (`mimetypes/64/text-x-markdown.svg`); aliases: text-markdown
- [x] `mimetypes/text-x-nim` (`mimetypes/64/text-x-nim.svg`)
- [x] `mimetypes/text-x-pascal` (`mimetypes/64/text-x-pascal.svg`)
- [x] `mimetypes/text-x-po` (`mimetypes/64/text-x-po.svg`)
- [x] `mimetypes/text-x-python` (`mimetypes/64/text-x-python.svg`); aliases: text-x-python2, text-x-python3
- [x] `mimetypes/text-x-qml` (`mimetypes/64/text-x-qml.svg`)
- [x] `mimetypes/text-x-r` (`mimetypes/64/text-x-r.svg`)
- [x] `mimetypes/text-x-rpm-spec` (`mimetypes/64/text-x-rpm-spec.svg`)
- [x] `mimetypes/text-x-scala` (`mimetypes/64/text-x-scala.svg`)
- [x] `mimetypes/text-x-tcl` (`mimetypes/64/text-x-tcl.svg`)
- [x] `mimetypes/text-x-texinfo` (`mimetypes/64/text-x-texinfo.svg`); aliases: text-x-nfo, text-x-readme
- [x] `mimetypes/video-mp4` (`mimetypes/64/video-mp4.svg`)
- [x] `mimetypes/video-webm` (`mimetypes/64/video-webm.svg`); aliases: video-mlt-playlist
- [x] `mimetypes/video-x-matroska` (`mimetypes/64/video-x-matroska.svg`)
- [x] `mimetypes/video-x-theora+ogg` (`mimetypes/64/video-x-theora+ogg.svg`); aliases: video-x-ogm+ogg
- [x] `mimetypes/video-x-wmv` (`mimetypes/64/video-x-wmv.svg`); aliases: video-x-ms-wmp, video-x-ms-wmv, video-x-msvideo
- [x] `mimetypes/virtualbox-hdd` (`mimetypes/64/virtualbox-hdd.svg`)
- [x] `mimetypes/virtualbox-ova` (`mimetypes/64/virtualbox-ova.svg`)
- [x] `mimetypes/virtualbox-ovf` (`mimetypes/64/virtualbox-ovf.svg`)
- [x] `mimetypes/virtualbox-vbox` (`mimetypes/64/virtualbox-vbox.svg`)
- [x] `mimetypes/virtualbox-vbox-extpack` (`mimetypes/64/virtualbox-vbox-extpack.svg`)
- [x] `mimetypes/virtualbox-vdi` (`mimetypes/64/virtualbox-vdi.svg`); aliases: application-x-vdi-disk
- [x] `mimetypes/virtualbox-vmdk` (`mimetypes/64/virtualbox-vmdk.svg`)
- [x] `mimetypes/x-media-podcast` (`mimetypes/64/x-media-podcast.svg`); aliases: podcast
- [x] `mimetypes/x-office-address-book` (`mimetypes/64/x-office-address-book.svg`)
- [x] `mimetypes/x-office-calendar` (`mimetypes/64/x-office-calendar.svg`); aliases: text-calendar, text-vcalendar
- [x] `mimetypes/x-office-contact` (`mimetypes/64/x-office-contact.svg`); aliases: application-x-nzb, text-directory, text-x-ldif, text-x-vcard, x-mail-distribution-list
- [x] `mimetypes/x-office-document` (`mimetypes/64/x-office-document.svg`); aliases: application-sxw, application-vnd.oasis.opendocument.text, application-vnd.oasis.opendocument.text-master, application-vnd.sun.xml.writer, application-vnd.sun.xml.writer.global, application-vnd.wordperfect, application-x-abiword, application-x-applix-word, application-x-kword, application-x-mswrite, libreoffice-master-document, libreoffice-oasis-master-document, libreoffice-oasis-text, libreoffice-text, odf
- [x] `mimetypes/x-office-drawing` (`mimetypes/64/x-office-drawing.svg`); aliases: application-vnd.oasis.opendocument.drawing, application-vnd.oasis.opendocument.graphics, application-vnd.stardivision.draw, application-vnd.sun.xml.draw, application-x-kontour, application-x-tgif, image-svg+xml, image-x-svg+xml, image-x-xfig, libreoffice-drawing, libreoffice-oasis-drawing
- [x] `mimetypes/x-office-presentation` (`mimetypes/64/x-office-presentation.svg`); aliases: application-vnd.oasis.opendocument.presentation, application-vnd.sun.xml.impress, libreoffice-oasis-presentation, libreoffice-presentation
- [x] `mimetypes/x-office-spreadsheet` (`mimetypes/64/x-office-spreadsheet.svg`); aliases: application-vnd.oasis.opendocument.spreadsheet, application-vnd.stardivision.calc, application-vnd.sun.xml.calc, application-x-applix-spreadsheet, application-x-gnumeric, application-x-quattropro, libreoffice-oasis-spreadsheet, libreoffice-spreadsheet

## D15: Applications (1 of 4)

- [x] `apps/TeamViewer-symbolic` (`apps/24/TeamViewer-symbolic.svg`)
- [x] `apps/accessories-character-map` (`apps/48/accessories-character-map.svg`)
- [x] `apps/akonadi-symbolic` (`apps/32/akonadi-symbolic.svg`)
- [x] `apps/akregator` (`apps/48/akregator.svg`); aliases: akregator-symbolic, org.kde.akregator
- [x] `apps/alligator` (`apps/48/alligator.svg`); aliases: alligator-symbolic, org.kde.alligator
- [x] `apps/amarok` (`apps/48/amarok.svg`); aliases: amarok-symbolic, org.kde.amarok
- [x] `apps/artikulate` (`apps/48/artikulate.svg`); aliases: org.kde.artikulate
- [x] `apps/baloo` (`apps/48/baloo.svg`)
- [x] `apps/blinken` (`apps/48/blinken.svg`); aliases: org.kde.blinken
- [x] `apps/blogilo` (`apps/48/blogilo.svg`)
- [x] `apps/bomber` (`apps/48/bomber.svg`); aliases: org.kde.bomber
- [x] `apps/bovo` (`apps/48/bovo.svg`); aliases: org.kde.bovo
- [x] `apps/breeze-settings` (`apps/48/breeze-settings.svg`)
- [x] `apps/buho` (`apps/48/buho.svg`)
- [x] `apps/calamares` (`apps/48/calamares.svg`)
- [x] `apps/calindori` (`apps/48/calindori.svg`)
- [x] `apps/cantata-symbolic` (`apps/32/cantata-symbolic.svg`)
- [x] `apps/cantor` (`apps/48/cantor.svg`); aliases: org.kde.cantor
- [x] `apps/cervisia` (`apps/48/cervisia.svg`)
- [x] `apps/choqok` (`apps/48/choqok.svg`)
- [x] `apps/crow-translate` (`apps/48/crow-translate.svg`); aliases: org.kde.CrowTranslate.svg
- [x] `apps/cuttlefish` (`apps/48/cuttlefish.svg`); aliases: org.kde.iconexplorer
- [x] `apps/digikam` (`apps/48/digikam.svg`); aliases: org.kde.digikam
- [x] `apps/dragonplayer` (`apps/48/dragonplayer.svg`)
- [x] `apps/falkon` (`apps/48/falkon.svg`); aliases: org.kde.falkon
- [x] `apps/fifteenpuzzle` (`apps/48/fifteenpuzzle.svg`); aliases: fifteenpuzzle-symbolic
- [x] `apps/fingerprint-gui` (`apps/48/fingerprint-gui.svg`)
- [x] `apps/firewall-config` (`apps/48/firewall-config.svg`)
- [x] `apps/gcompris-qt` (`apps/48/gcompris-qt.svg`)
- [x] `apps/granatier` (`apps/48/granatier.svg`); aliases: org.kde.granatier
- [x] `apps/hotspot-symbolic` (`apps/32/hotspot-symbolic.svg`)
- [x] `apps/juk` (`apps/48/juk.svg`); aliases: org.kde.juk
- [x] `apps/juliabackend` (`apps/48/juliabackend.svg`)
- [x] `apps/k3b` (`apps/48/k3b.svg`)
- [x] `apps/kaffeine` (`apps/48/kaffeine.svg`)
- [x] `apps/kajongg` (`apps/48/kajongg.svg`)
- [x] `apps/kalarm` (`apps/48/kalarm.svg`); aliases: kalarm-symbolic
- [x] `apps/kalgebra` (`apps/48/kalgebra.svg`); aliases: kalgebrabackend, org.kde.kalgebra
- [x] `apps/kalzium` (`apps/48/kalzium.svg`); aliases: org.kde.kalzium
- [x] `apps/kamoso` (`apps/48/kamoso.svg`); aliases: org.kde.kamoso
- [x] `apps/kanagram` (`apps/48/kanagram.svg`); aliases: org.kde.kanagram
- [x] `apps/kapman` (`apps/48/kapman.svg`); aliases: org.kde.kapman

## D16: Applications (2 of 4)

- [x] `apps/kapptemplate` (`apps/48/kapptemplate.svg`)
- [x] `apps/karbon` (`apps/48/karbon.svg`); aliases: calligrakarbon
- [x] `apps/katomic` (`apps/48/katomic.svg`); aliases: org.kde.katomic
- [x] `apps/kblackbox` (`apps/48/kblackbox.svg`); aliases: org.kde.kblackbox
- [x] `apps/kblocks` (`apps/48/kblocks.svg`); aliases: org.kde.kblocks
- [x] `apps/kblogger` (`apps/48/kblogger.svg`)
- [x] `apps/kbreakout` (`apps/48/kbreakout.svg`); aliases: org.kde.kbreakout
- [x] `apps/kbruch` (`apps/48/kbruch.svg`); aliases: org.kde.kbruch
- [x] `apps/kcachegrind` (`apps/48/kcachegrind.svg`); aliases: org.kde.kcachegrind
- [x] `apps/kcolorchooser` (`apps/48/kcolorchooser.svg`); aliases: org.kde.kcolorchooser
- [x] `apps/kde-im-log-viewer` (`apps/48/kde-im-log-viewer.svg`)
- [x] `apps/kdenlive` (`apps/48/kdenlive.svg`); aliases: org.kde.kdenlive
- [x] `apps/kdesrc-build` (`apps/48/kdesrc-build.svg`); aliases: kde-builder
- [x] `apps/kdesvn` (`apps/48/kdesvn.svg`)
- [x] `apps/kdiamond` (`apps/48/kdiamond.svg`); aliases: org.kde.kdiamond
- [x] `apps/kexi` (`apps/48/kexi.svg`); aliases: calligrakexi
- [x] `apps/kfontview` (`apps/48/kfontview.svg`)
- [x] `apps/kfourinline` (`apps/48/kfourinline.svg`); aliases: org.kde.kfourinline
- [x] `apps/kgeography` (`apps/48/kgeography.svg`); aliases: org.kde.kgeography
- [x] `apps/kgpg-symbolic` (`apps/24/kgpg-symbolic.svg`)
- [x] `apps/khangman` (`apps/48/khangman.svg`); aliases: org.kde.khangman
- [x] `apps/kig` (`apps/48/kig.svg`); aliases: org.kde.kig
- [x] `apps/kile` (`apps/48/kile.svg`); aliases: org.kde.kile
- [x] `apps/kimagemapeditor` (`apps/48/kimagemapeditor.svg`)
- [x] `apps/kipi-dngconverter` (`apps/48/kipi-dngconverter.svg`)
- [x] `apps/kipi-expoblending` (`apps/48/kipi-expoblending.svg`)
- [x] `apps/kipi-panorama` (`apps/48/kipi-panorama.svg`)
- [x] `apps/kirigami-gallery` (`apps/48/kirigami-gallery.svg`)
- [x] `apps/kiriki` (`apps/48/kiriki.svg`); aliases: org.kde.kiriki
- [x] `apps/kirogi` (`apps/48/kirogi.svg`)
- [x] `apps/kiten` (`apps/48/kiten.svg`); aliases: org.kde.kiten
- [x] `apps/kjumpingcube` (`apps/48/kjumpingcube.svg`); aliases: org.kde.kjumpingcube
- [x] `apps/kleopatra` (`apps/48/kleopatra.svg`); aliases: kleopatra-symbolic
- [x] `apps/klines` (`apps/48/klines.svg`)
- [x] `apps/kmag` (`apps/48/kmag.svg`)
- [x] `apps/kmahjongg` (`apps/48/kmahjongg.svg`)
- [x] `apps/kmplayer` (`apps/48/kmplayer.svg`)
- [x] `apps/kmplot` (`apps/48/kmplot.svg`); aliases: org.kde.kmplot
- [x] `apps/kmymoney` (`apps/48/kmymoney.svg`)
- [x] `apps/knetattach` (`apps/48/knetattach.svg`)
- [x] `apps/knights` (`apps/48/knights.svg`); aliases: org.kde.knights
- [x] `apps/knotes` (`apps/48/knotes.svg`); aliases: knotes-symbolic

## D17: Applications (3 of 4)

- [x] `apps/kolf` (`apps/48/kolf.svg`); aliases: org.kde.kolf
- [x] `apps/kolourpaint` (`apps/48/kolourpaint.svg`); aliases: org.kde.kolourpaint
- [x] `apps/konversation` (`apps/48/konversation.svg`); aliases: konversation-symbolic, org.kde.konversation
- [x] `apps/kopete` (`apps/48/kopete.svg`); aliases: kopete-symbolic, org.kde.kopete
- [x] `apps/korg-todo` (`apps/48/korg-todo.svg`)
- [x] `apps/kpat` (`apps/48/kpat.svg`); aliases: org.kde.kpat
- [x] `apps/kphotoalbum` (`apps/48/kphotoalbum.svg`); aliases: org.kde.kphotoalbum
- [x] `apps/krdc` (`apps/48/krdc.svg`); aliases: org.kde.krdc
- [x] `apps/krename` (`apps/48/krename.svg`); aliases: org.kde.krename
- [x] `apps/krfb` (`apps/48/krfb.svg`); aliases: krfb-symbolic
- [x] `apps/kronometer` (`apps/48/kronometer.svg`); aliases: ktimer, org.kde.kronometer
- [x] `apps/kruler` (`apps/48/kruler.svg`); aliases: kruler-symbolic, org.kde.kruler
- [x] `apps/krusader_root` (`apps/48/krusader_root.svg`)
- [x] `apps/krusader_user` (`apps/48/krusader_user.svg`)
- [x] `apps/kshisen` (`apps/48/kshisen.svg`)
- [x] `apps/ksirk` (`apps/48/ksirk.svg`); aliases: org.kde.ksirk
- [x] `apps/kstars` (`apps/48/kstars.svg`); aliases: org.kde.kstars
- [x] `apps/kteatime` (`apps/48/kteatime.svg`); aliases: kteatime-symbolic, org.kde.kteatime
- [x] `apps/ktimetracker` (`apps/48/ktimetracker.svg`); aliases: org.kde.ktimetracker
- [x] `apps/ktnef` (`apps/48/ktnef.svg`)
- [x] `apps/ktouch` (`apps/48/ktouch.svg`); aliases: org.kde.ktouch
- [x] `apps/ktrip` (`apps/48/ktrip.svg`); aliases: org.kde.ktrip
- [x] `apps/kube-mail` (`apps/48/kube-mail.svg`)
- [x] `apps/kuiviewer` (`apps/48/kuiviewer.svg`); aliases: org.kde.kuiviewer
- [x] `apps/kuser` (`apps/48/kuser.svg`)
- [x] `apps/kwave` (`apps/48/kwave.svg`)
- [x] `apps/kxstitch` (`apps/48/kxstitch.svg`); aliases: org.kde.kxstitch
- [x] `apps/labplot` (`apps/48/labplot.svg`); aliases: labplot2, org.kde.labplot2
- [x] `apps/latte-dock` (`apps/48/latte-dock.svg`)
- [x] `apps/lokalize` (`apps/48/lokalize.svg`); aliases: org.kde.lokalize
- [x] `apps/massif-visualizer` (`apps/48/massif-visualizer.svg`); aliases: org.kde.massif-visualizer, actions/financial-investments
- [x] `apps/minuet` (`apps/48/minuet.svg`); aliases: org.kde.minuet
- [x] `apps/nota` (`apps/48/nota.svg`); aliases: org.kde.nota
- [x] `apps/ntfs-config` (`apps/48/ntfs-config.svg`)
- [x] `apps/octave` (`apps/48/octave.svg`); aliases: octavebackend
- [x] `apps/okteta` (`apps/48/okteta.svg`); aliases: org.kde.okteta
- [x] `apps/okular` (`apps/48/okular.svg`); aliases: graphics-viewer-document, graphics-viewer-document-symbolic, org.kde.okular
- [x] `apps/org.fedoraproject.AnacondaInstaller` (`apps/48/org.fedoraproject.AnacondaInstaller.svg`)
- [x] `apps/org.kde.Ikona` (`apps/48/org.kde.Ikona.svg`)
- [x] `apps/org.kde.kongress` (`apps/48/org.kde.kongress.svg`)
- [x] `apps/org.kde.kontrast` (`apps/48/org.kde.kontrast.svg`)
- [x] `apps/org.kde.neochat` (`apps/48/org.kde.neochat.svg`)

## D18: Applications (4 of 4)

- [x] `apps/parley` (`apps/48/parley.svg`)
- [x] `apps/phonon-gstreamer` (`apps/48/phonon-gstreamer.svg`)
- [x] `apps/photolayoutseditor` (`apps/48/photolayoutseditor.svg`)
- [x] `apps/planetkde` (`apps/48/planetkde.svg`)
- [x] `apps/plank` (`apps/48/plank.svg`)
- [x] `apps/planwork` (`apps/48/planwork.svg`); aliases: calligraplanwork, korgac, korgac-symbolic, kplato
- [x] `apps/plasma-browser-integration` (`apps/64/plasma-browser-integration.svg`); aliases: plasma-browser-integration-symbolic
- [x] `apps/plasma-media-center` (`apps/48/plasma-media-center.svg`)
- [x] `apps/plasma-nano` (`apps/48/plasma-nano.svg`)
- [x] `apps/plasmavault` (`apps/64/plasmavault.svg`); aliases: plasmavault-symbolic
- [x] `apps/preferences-desktop-font-installer` (`apps/48/preferences-desktop-font-installer.svg`)
- [x] `apps/puremaps` (`apps/48/puremaps.svg`)
- [x] `apps/quassel-symbolic` (`apps/32/quassel-symbolic.svg`)
- [x] `apps/qupzilla` (`apps/48/qupzilla.svg`)
- [x] `apps/rekonq` (`apps/48/rekonq.svg`)
- [x] `apps/rocs` (`apps/48/rocs.svg`)
- [x] `apps/sharedlib` (`apps/64/sharedlib.svg`)
- [x] `apps/sheets` (`apps/48/sheets.svg`); aliases: calligrasheets, kchart, kspread, actions/financial-report
- [x] `apps/showfoto` (`apps/48/showfoto.svg`)
- [x] `apps/skanpage` (`apps/48/skanpage.svg`)
- [x] `apps/skladnik` (`apps/48/skladnik.svg`)
- [x] `apps/skrooge` (`apps/48/skrooge.svg`); aliases: org.kde.skrooge, skrooge-initial
- [x] `apps/skrooge-black` (`apps/48/skrooge-black.svg`)
- [x] `apps/smb4k` (`apps/48/smb4k.svg`)
- [x] `apps/step` (`apps/48/step.svg`)
- [x] `apps/subtitlecomposer` (`apps/48/subtitlecomposer.svg`)
- [x] `apps/sweeper` (`apps/48/sweeper.svg`)
- [x] `apps/symboleditor` (`apps/48/symboleditor.svg`)
- [x] `apps/telepathy-kde` (`apps/48/telepathy-kde.svg`)
- [x] `apps/ubiquity-kde` (`apps/48/ubiquity-kde.svg`)
- [x] `apps/umbrello` (`apps/48/umbrello.svg`); aliases: org.kde.umbrello
- [x] `apps/usb-creator-kde` (`apps/48/usb-creator-kde.svg`)
- [x] `apps/utilities-energy-monitor` (`apps/48/utilities-energy-monitor.svg`)
- [x] `apps/virt-manager-symbolic` (`apps/24/virt-manager-symbolic.svg`)
- [x] `apps/vlc-symbolic` (`apps/24/vlc-symbolic.svg`)
- [x] `apps/vvave` (`apps/48/vvave.svg`); aliases: org.kde.vvave
- [x] `apps/wayland` (`apps/48/wayland.svg`)
- [x] `apps/wine-symbolic` (`apps/24/wine-symbolic.svg`)
- [x] `apps/words` (`apps/48/words.svg`); aliases: calligrawords, kword
- [x] `apps/yakuake` (`apps/48/yakuake.svg`); aliases: yakuake-symbolic
- [x] `apps/zanshin` (`apps/48/zanshin.svg`)

## D19: Plasma applets and user pictures

- [x] `applets/applets-template` (`applets/256/applets-template.svg`)
- [x] `applets/car` (`applets/24/car.svg`); aliases: actions/view-financial-account-asset, actions/view-financial-account-asset-symbolic
- [x] `applets/empty` (`applets/256/empty.svg`)
- [x] `applets/hands-free` (`applets/24/hands-free.svg`)
- [x] `applets/hifi` (`applets/24/hifi.svg`)
- [x] `applets/org.kde.ktpcontactlist` (`applets/256/org.kde.ktpcontactlist.svg`)
- [x] `applets/org.kde.muonnotifier` (`applets/256/org.kde.muonnotifier.svg`)
- [x] `applets/org.kde.plasma.activitybar` (`applets/256/org.kde.plasma.activitybar.svg`)
- [x] `applets/org.kde.plasma.analogclock` (`applets/256/org.kde.plasma.analogclock.svg`)
- [x] `applets/org.kde.plasma.battery` (`applets/256/org.kde.plasma.battery.svg`)
- [x] `applets/org.kde.plasma.binaryclock` (`applets/256/org.kde.plasma.binaryclock.svg`)
- [x] `applets/org.kde.plasma.calculator` (`applets/256/org.kde.plasma.calculator.svg`)
- [x] `applets/org.kde.plasma.calendar` (`applets/256/org.kde.plasma.calendar.svg`); aliases: org.kde.plasma.date
- [x] `applets/org.kde.plasma.clipboard` (`applets/256/org.kde.plasma.clipboard.svg`)
- [x] `applets/org.kde.plasma.colorpicker` (`applets/256/org.kde.plasma.colorpicker.svg`)
- [x] `applets/org.kde.plasma.comic` (`applets/256/org.kde.plasma.comic.svg`)
- [x] `applets/org.kde.plasma.devicenotifier` (`applets/256/org.kde.plasma.devicenotifier.svg`)
- [x] `applets/org.kde.plasma.digitalclock` (`applets/256/org.kde.plasma.digitalclock.svg`)
- [x] `applets/org.kde.plasma.diskquota` (`applets/256/org.kde.plasma.diskquota.svg`)
- [x] `applets/org.kde.plasma.fifteenpuzzle` (`applets/256/org.kde.plasma.fifteenpuzzle.svg`)
- [x] `applets/org.kde.plasma.folder` (`applets/256/org.kde.plasma.folder.svg`)
- [x] `applets/org.kde.plasma.frame` (`applets/256/org.kde.plasma.frame.svg`)
- [x] `applets/org.kde.plasma.fuzzyclock` (`applets/256/org.kde.plasma.fuzzyclock.svg`)
- [x] `applets/org.kde.plasma.icontasks` (`applets/256/org.kde.plasma.icontasks.svg`)
- [x] `applets/org.kde.plasma.kicker` (`applets/256/org.kde.plasma.kicker.svg`)
- [x] `applets/org.kde.plasma.kickerdash` (`applets/256/org.kde.plasma.kickerdash.svg`)
- [x] `applets/org.kde.plasma.kickoff` (`applets/256/org.kde.plasma.kickoff.svg`)
- [x] `applets/org.kde.plasma.kickofflegacy` (`applets/256/org.kde.plasma.kickofflegacy.svg`)
- [x] `applets/org.kde.plasma.mediacontroller` (`applets/256/org.kde.plasma.mediacontroller.svg`)
- [x] `applets/org.kde.plasma.networkmanagement` (`applets/256/org.kde.plasma.networkmanagement.svg`)
- [x] `applets/org.kde.plasma.notes` (`applets/256/org.kde.plasma.notes.svg`)
- [x] `applets/org.kde.plasma.pager` (`applets/256/org.kde.plasma.pager.svg`)
- [x] `applets/org.kde.plasma.quicklaunch` (`applets/256/org.kde.plasma.quicklaunch.svg`)
- [x] `applets/org.kde.plasma.showActivityManager` (`applets/256/org.kde.plasma.showActivityManager.svg`)
- [x] `applets/org.kde.plasma.systemloadviewer` (`applets/256/org.kde.plasma.systemloadviewer.svg`)
- [x] `applets/org.kde.plasma.systemmonitor.cpu` (`applets/256/org.kde.plasma.systemmonitor.cpu.svg`)
- [x] `applets/org.kde.plasma.systemmonitor.diskactivity` (`applets/256/org.kde.plasma.systemmonitor.diskactivity.svg`)
- [x] `applets/org.kde.plasma.systemmonitor.diskusage` (`applets/256/org.kde.plasma.systemmonitor.diskusage.svg`)
- [x] `applets/org.kde.plasma.systemmonitor.memory` (`applets/256/org.kde.plasma.systemmonitor.memory.svg`)
- [x] `applets/org.kde.plasma.systemmonitor.net` (`applets/256/org.kde.plasma.systemmonitor.net.svg`)
- [x] `applets/org.kde.plasma.systemtray` (`applets/256/org.kde.plasma.systemtray.svg`)
- [x] `applets/org.kde.plasma.taskmanager` (`applets/256/org.kde.plasma.taskmanager.svg`)
- [x] `applets/org.kde.plasma.timer` (`applets/256/org.kde.plasma.timer.svg`)
- [x] `applets/org.kde.plasma.userswitcher` (`applets/256/org.kde.plasma.userswitcher.svg`)
- [x] `applets/org.kde.plasma.vault` (`applets/256/org.kde.plasma.vault.svg`)
- [x] `applets/org.kde.plasma.volume` (`applets/256/org.kde.plasma.volume.svg`)
- [x] `applets/org.kde.plasma.windowlist` (`applets/256/org.kde.plasma.windowlist.svg`)
- [x] `applets/portable` (`applets/24/portable.svg`)
- [x] `applets/user-ada-lovelace` (`applets/128/user-ada-lovelace.svg`)
- [x] `applets/user-alice-in-wonderland` (`applets/128/user-alice-in-wonderland.svg`)
- [x] `applets/user-grace-hopper` (`applets/128/user-grace-hopper.svg`)
- [x] `applets/user-leonardo-da-vinci` (`applets/128/user-leonardo-da-vinci.svg`)
- [x] `applets/user-mahatma-gandhi` (`applets/128/user-mahatma-gandhi.svg`)
- [x] `applets/user-man` (`applets/128/user-man.svg`)
- [x] `applets/user-mowgli` (`applets/128/user-mowgli.svg`)
- [x] `applets/user-none` (`applets/128/user-none.svg`)

## D20: Window effects

- [x] `applets/preferences-system-windows-effect-blur` (`applets/64/preferences-system-windows-effect-blur.svg`)
- [x] `applets/preferences-system-windows-effect-contrast` (`applets/64/preferences-system-windows-effect-contrast.svg`)
- [x] `applets/preferences-system-windows-effect-coverswitch` (`applets/64/preferences-system-windows-effect-coverswitch.svg`)
- [x] `applets/preferences-system-windows-effect-cubeslide` (`applets/64/preferences-system-windows-effect-cubeslide.svg`)
- [x] `applets/preferences-system-windows-effect-desktopgrid` (`applets/64/preferences-system-windows-effect-desktopgrid.svg`)
- [x] `applets/preferences-system-windows-effect-dialog-parent` (`applets/64/preferences-system-windows-effect-dialog-parent.svg`)
- [x] `applets/preferences-system-windows-effect-diminactive` (`applets/64/preferences-system-windows-effect-diminactive.svg`)
- [x] `applets/preferences-system-windows-effect-dimscreen` (`applets/64/preferences-system-windows-effect-dimscreen.svg`)
- [x] `applets/preferences-system-windows-effect-fade` (`applets/64/preferences-system-windows-effect-fade.svg`)
- [x] `applets/preferences-system-windows-effect-fadedesktop` (`applets/64/preferences-system-windows-effect-fadedesktop.svg`)
- [x] `applets/preferences-system-windows-effect-fallapart` (`applets/64/preferences-system-windows-effect-fallapart.svg`)
- [x] `applets/preferences-system-windows-effect-flipswitch` (`applets/64/preferences-system-windows-effect-flipswitch.svg`); aliases: preferences-system-tabbox
- [x] `applets/preferences-system-windows-effect-glide` (`applets/64/preferences-system-windows-effect-glide.svg`)
- [x] `applets/preferences-system-windows-effect-highlightwindow` (`applets/64/preferences-system-windows-effect-highlightwindow.svg`)
- [x] `applets/preferences-system-windows-effect-invert` (`applets/64/preferences-system-windows-effect-invert.svg`)
- [x] `applets/preferences-system-windows-effect-kscreen` (`applets/64/preferences-system-windows-effect-kscreen.svg`)
- [x] `applets/preferences-system-windows-effect-login` (`applets/64/preferences-system-windows-effect-login.svg`)
- [x] `applets/preferences-system-windows-effect-logout` (`applets/64/preferences-system-windows-effect-logout.svg`)
- [x] `applets/preferences-system-windows-effect-magiclamp` (`applets/64/preferences-system-windows-effect-magiclamp.svg`)
- [x] `applets/preferences-system-windows-effect-magnifier` (`applets/64/preferences-system-windows-effect-magnifier.svg`)
- [x] `applets/preferences-system-windows-effect-maximize` (`applets/64/preferences-system-windows-effect-maximize.svg`)
- [x] `applets/preferences-system-windows-effect-minimize` (`applets/64/preferences-system-windows-effect-minimize.svg`)
- [x] `applets/preferences-system-windows-effect-mouseclick` (`applets/64/preferences-system-windows-effect-mouseclick.svg`)
- [x] `applets/preferences-system-windows-effect-mousemark` (`applets/64/preferences-system-windows-effect-mousemark.svg`)
- [x] `applets/preferences-system-windows-effect-presentwindows` (`applets/64/preferences-system-windows-effect-presentwindows.svg`)
- [x] `applets/preferences-system-windows-effect-resize` (`applets/64/preferences-system-windows-effect-resize.svg`)
- [x] `applets/preferences-system-windows-effect-scale-in` (`applets/64/preferences-system-windows-effect-scale-in.svg`)
- [x] `applets/preferences-system-windows-effect-screenedge` (`applets/64/preferences-system-windows-effect-screenedge.svg`)
- [x] `applets/preferences-system-windows-effect-screenshot` (`applets/64/preferences-system-windows-effect-screenshot.svg`); aliases: applets-screenshooter
- [x] `applets/preferences-system-windows-effect-showfps` (`applets/64/preferences-system-windows-effect-showfps.svg`)
- [x] `applets/preferences-system-windows-effect-showpaint` (`applets/64/preferences-system-windows-effect-showpaint.svg`)
- [x] `applets/preferences-system-windows-effect-slide` (`applets/64/preferences-system-windows-effect-slide.svg`)
- [x] `applets/preferences-system-windows-effect-slideback` (`applets/64/preferences-system-windows-effect-slideback.svg`)
- [x] `applets/preferences-system-windows-effect-slidingpopups` (`applets/64/preferences-system-windows-effect-slidingpopups.svg`)
- [x] `applets/preferences-system-windows-effect-startupfeedback` (`applets/64/preferences-system-windows-effect-startupfeedback.svg`)
- [x] `applets/preferences-system-windows-effect-thumbnailaside` (`applets/64/preferences-system-windows-effect-thumbnailaside.svg`)
- [x] `applets/preferences-system-windows-effect-trackmouse` (`applets/64/preferences-system-windows-effect-trackmouse.svg`)
- [x] `applets/preferences-system-windows-effect-translucency` (`applets/64/preferences-system-windows-effect-translucency.svg`)
- [x] `applets/preferences-system-windows-effect-windowaperture` (`applets/64/preferences-system-windows-effect-windowaperture.svg`)
- [x] `applets/preferences-system-windows-effect-wobblywindows` (`applets/64/preferences-system-windows-effect-wobblywindows.svg`)
- [x] `applets/preferences-system-windows-effect-zoom` (`applets/64/preferences-system-windows-effect-zoom.svg`)

## D21: Certificates and barcodes

- [x] `actions/view-barcode` (`actions/24/view-barcode.svg`); aliases: view-barcode-symbolic
- [x] `actions/view-barcode-add` (`actions/24/view-barcode-add.svg`); aliases: view-barcode-add-symbolic
- [x] `actions/view-barcode-qr` (`actions/32/view-barcode-qr.svg`); aliases: view-barcode-qr-symbolic
- [x] `actions/view-certificate` (`actions/24/view-certificate.svg`); aliases: secure-card, secure-card-symbolic, view-certificate-symbolic
- [x] `actions/view-certificate-add` (`actions/24/view-certificate-add.svg`); aliases: view-certificate-add-symbolic
- [x] `actions/view-certificate-export` (`actions/24/view-certificate-export.svg`); aliases: view-certificate-export-symbolic
- [x] `actions/view-certificate-export-secret` (`actions/24/view-certificate-export-secret.svg`); aliases: view-certificate-export-secret-symbolic
- [x] `actions/view-certificate-export-server` (`actions/24/view-certificate-export-server.svg`); aliases: view-certificate-export-server-symbolic
- [x] `actions/view-certificate-import` (`actions/24/view-certificate-import.svg`); aliases: view-certificate-import-symbolic
- [x] `actions/view-certificate-server-configure` (`actions/24/view-certificate-server-configure.svg`); aliases: view-certificate-server-configure-symbolic
- [x] `actions/view-certificate-sign` (`actions/24/view-certificate-sign.svg`); aliases: view-certificate-sign-symbolic

## D22: Finance

- [x] `actions/financial-account` (`actions/48/financial-account.svg`)
- [x] `actions/financial-categories` (`actions/48/financial-categories.svg`)
- [x] `actions/financial-list` (`actions/48/financial-list.svg`)
- [x] `actions/institution` (`actions/48/institution.svg`)
- [x] `actions/percent` (`actions/32/percent.svg`); aliases: percent-symbolic
- [x] `actions/skg-chart-bubble` (`actions/24/skg-chart-bubble.svg`); aliases: skg-chart-bubble-symbolic
- [x] `actions/skrooge_less` (`actions/24/skrooge_less.svg`); aliases: skrooge_less-symbolic
- [x] `actions/skrooge_more` (`actions/24/skrooge_more.svg`); aliases: skrooge_more-symbolic
- [x] `actions/skrooge_much_less` (`actions/24/skrooge_much_less.svg`); aliases: skrooge_much_less-symbolic
- [x] `actions/skrooge_much_more` (`actions/24/skrooge_much_more.svg`); aliases: skrooge_much_more-symbolic
- [x] `actions/skrooge_type` (`actions/24/skrooge_type.svg`); aliases: skrooge_type-symbolic
- [x] `actions/taxes-finances` (`actions/32/taxes-finances.svg`); aliases: taxes-finances-symbolic
- [x] `actions/view-currency-list` (`actions/24/view-currency-list.svg`); aliases: view-currency-list-symbolic
- [x] `actions/view-financial-account` (`actions/24/view-financial-account.svg`); aliases: view-financial-account-symbolic
- [x] `actions/view-financial-account-add` (`actions/24/view-financial-account-add.svg`); aliases: view-financial-account-add-symbolic
- [x] `actions/view-financial-account-asset-closed` (`actions/24/view-financial-account-asset-closed.svg`); aliases: view-financial-account-asset-closed-symbolic
- [x] `actions/view-financial-account-cash` (`actions/24/view-financial-account-cash.svg`); aliases: view-financial-account-cash-symbolic
- [x] `actions/view-financial-account-cash-closed` (`actions/24/view-financial-account-cash-closed.svg`); aliases: view-financial-account-cash-closed-symbolic
- [x] `actions/view-financial-account-checking` (`actions/24/view-financial-account-checking.svg`); aliases: view-financial-account-checking-symbolic
- [x] `actions/view-financial-account-checking-closed` (`actions/24/view-financial-account-checking-closed.svg`); aliases: view-financial-account-checking-closed-symbolic
- [x] `actions/view-financial-account-close` (`actions/24/view-financial-account-close.svg`); aliases: view-financial-account-close-symbolic
- [x] `actions/view-financial-account-closed` (`actions/24/view-financial-account-closed.svg`); aliases: view-financial-account-closed-symbolic
- [x] `actions/view-financial-account-credit-card` (`actions/24/view-financial-account-credit-card.svg`); aliases: skrooge_credit_card, skrooge_credit_card-symbolic, view-financial-account-credit-card-symbolic
- [x] `actions/view-financial-account-credit-card-closed` (`actions/24/view-financial-account-credit-card-closed.svg`); aliases: view-financial-account-credit-card-closed-symbolic
- [x] `actions/view-financial-account-delete` (`actions/24/view-financial-account-delete.svg`); aliases: view-financial-account-delete-symbolic
- [x] `actions/view-financial-account-edit` (`actions/24/view-financial-account-edit.svg`); aliases: view-financial-account-edit-symbolic
- [x] `actions/view-financial-account-investment` (`actions/24/view-financial-account-investment.svg`); aliases: view-financial-account-investment-symbolic
- [x] `actions/view-financial-account-investment-closed` (`actions/24/view-financial-account-investment-closed.svg`); aliases: view-financial-account-investment-closed-symbolic
- [x] `actions/view-financial-account-investment-security` (`actions/24/view-financial-account-investment-security.svg`); aliases: view-financial-account-investment-security-symbolic
- [x] `actions/view-financial-account-investment-security-closed` (`actions/24/view-financial-account-investment-security-closed.svg`); aliases: view-financial-account-investment-security-closed-symbolic
- [x] `actions/view-financial-account-liability` (`actions/24/view-financial-account-liability.svg`); aliases: view-financial-account-liability-symbolic
- [x] `actions/view-financial-account-liability-closed` (`actions/24/view-financial-account-liability-closed.svg`); aliases: view-financial-account-liability-closed-symbolic
- [x] `actions/view-financial-account-loan` (`actions/24/view-financial-account-loan.svg`); aliases: view-financial-account-loan-symbolic
- [x] `actions/view-financial-account-loan-closed` (`actions/24/view-financial-account-loan-closed.svg`); aliases: view-financial-account-loan-closed-symbolic
- [x] `actions/view-financial-account-reopen` (`actions/24/view-financial-account-reopen.svg`); aliases: view-financial-account-reopen-symbolic
- [x] `actions/view-financial-account-savings` (`actions/24/view-financial-account-savings.svg`); aliases: view-financial-account-savings-symbolic
- [x] `actions/view-financial-account-savings-closed` (`actions/24/view-financial-account-savings-closed.svg`); aliases: view-financial-account-savings-closed-symbolic
- [x] `actions/view-financial-budget` (`actions/24/view-financial-budget.svg`); aliases: view-financial-budget-symbolic
- [x] `actions/view-financial-category` (`actions/24/view-financial-category.svg`); aliases: view-financial-category-symbolic
- [x] `actions/view-financial-category-add` (`actions/24/view-financial-category-add.svg`); aliases: view-financial-category-add-symbolic
- [x] `actions/view-financial-category-delete` (`actions/24/view-financial-category-delete.svg`); aliases: view-financial-category-delete-symbolic
- [x] `actions/view-financial-category-edit` (`actions/24/view-financial-category-edit.svg`); aliases: view-financial-category-edit-symbolic
- [x] `actions/view-financial-category-expense` (`actions/24/view-financial-category-expense.svg`); aliases: view-categories-expenditures, view-categories-expenditures-symbolic, view-financial-category-expense-symbolic
- [x] `actions/view-financial-category-income` (`actions/24/view-financial-category-income.svg`); aliases: view-categories-incomes, view-categories-incomes-symbolic, view-financial-category-income-symbolic
- [x] `actions/view-financial-list` (`actions/24/view-financial-list.svg`); aliases: view-financial-list-symbolic
- [x] `actions/view-financial-transfer-reconcile` (`actions/24/view-financial-transfer-reconcile.svg`); aliases: view-financial-transfer-reconcile-symbolic
- [x] `actions/view-financial-transfer-reconciled` (`actions/24/view-financial-transfer-reconciled.svg`); aliases: view-financial-transfer-reconciled-symbolic
- [x] `actions/view-financial-transfer-unreconciled` (`actions/24/view-financial-transfer-unreconciled.svg`); aliases: view-financial-transfer-unreconciled-symbolic
- [x] `actions/view-institution` (`actions/64/view-institution.svg`); aliases: view-bank, view-bank-symbolic, view-institution-symbolic, places/folder-library, places/folder-library-symbolic
- [x] `actions/view-institution-add` (`actions/24/view-institution-add.svg`); aliases: view-bank-add, view-bank-add-symbolic, view-institution-add-symbolic
- [x] `actions/view-institution-delete` (`actions/24/view-institution-delete.svg`); aliases: view-bank-delete, view-bank-delete-symbolic, view-institution-delete-symbolic
- [x] `actions/view-institution-edit` (`actions/24/view-institution-edit.svg`); aliases: view-bank-edit, view-bank-edit-symbolic, view-institution-edit-symbolic

## D23: Version control and debugging

- [x] `actions/debug-execute-from-cursor` (`actions/24/debug-execute-from-cursor.svg`); aliases: debug-execute-from-cursor-symbolic
- [x] `actions/debug-execute-to-cursor` (`actions/24/debug-execute-to-cursor.svg`); aliases: debug-execute-to-cursor-symbolic
- [x] `actions/debug-run` (`actions/24/debug-run.svg`); aliases: debug-run-symbolic
- [x] `actions/debug-run-cursor` (`actions/24/debug-run-cursor.svg`); aliases: debug-run-cursor-symbolic
- [x] `actions/debug-step-instruction` (`actions/24/debug-step-instruction.svg`); aliases: debug-step-instruction-symbolic
- [x] `actions/debug-step-into` (`actions/24/debug-step-into.svg`); aliases: debug-step-into-symbolic
- [x] `actions/debug-step-into-instruction` (`actions/24/debug-step-into-instruction.svg`); aliases: debug-step-into-instruction-symbolic
- [x] `actions/debug-step-out` (`actions/24/debug-step-out.svg`); aliases: debug-step-out-symbolic
- [x] `actions/debug-step-over` (`actions/24/debug-step-over.svg`); aliases: debug-step-over-symbolic
- [x] `actions/merge` (`actions/24/merge.svg`); aliases: merge-symbolic
- [x] `actions/split` (`actions/24/split.svg`); aliases: split-symbolic
- [x] `actions/state-fork` (`actions/24/state-fork.svg`); aliases: state-fork-symbolic
- [x] `actions/stateshape` (`actions/24/stateshape.svg`); aliases: stateshape-symbolic, statetool, statetool-symbolic
- [x] `actions/vcs-branch` (`actions/24/vcs-branch.svg`); aliases: vcs-branch-symbolic
- [x] `actions/vcs-branch-delete` (`actions/24/vcs-branch-delete.svg`); aliases: vcs-branch-delete-symbolic
- [x] `actions/vcs-commit` (`actions/24/vcs-commit.svg`); aliases: svn-commit, svn-commit-symbolic, vcs-commit-symbolic
- [x] `actions/vcs-commit-cvs-cervisia` (`actions/24/vcs-commit-cvs-cervisia.svg`); aliases: vcs-commit-cvs-cervisia-symbolic
- [x] `actions/vcs-diff` (`actions/24/vcs-diff.svg`); aliases: vcs-diff-symbolic
- [x] `actions/vcs-diff-cvs-cervisia` (`actions/24/vcs-diff-cvs-cervisia.svg`); aliases: vcs-diff-cvs-cervisia-symbolic
- [x] `actions/vcs-merge` (`actions/24/vcs-merge.svg`); aliases: vcs-merge-symbolic
- [x] `actions/vcs-merge-request` (`actions/24/vcs-merge-request.svg`); aliases: vcs-merge-request-symbolic
- [x] `actions/vcs-pull` (`actions/24/vcs-pull.svg`); aliases: svn-update, svn-update-symbolic, vcs-pull-symbolic
- [x] `actions/vcs-push` (`actions/24/vcs-push.svg`); aliases: vcs-push-symbolic
- [x] `actions/vcs-remove-cvs-cervisia` (`actions/24/vcs-remove-cvs-cervisia.svg`); aliases: vcs-remove-cvs-cervisia-symbolic
- [x] `actions/vcs-stash` (`actions/24/vcs-stash.svg`); aliases: vcs-stash-symbolic
- [x] `actions/vcs-stash-pop` (`actions/24/vcs-stash-pop.svg`); aliases: vcs-stash-pop-symbolic
- [x] `actions/vcs-status-cvs-cervisia` (`actions/24/vcs-status-cvs-cervisia.svg`); aliases: vcs-status-cvs-cervisia-symbolic
- [x] `actions/vcs-update-cvs-cervisia` (`actions/24/vcs-update-cvs-cervisia.svg`); aliases: vcs-update-cvs-cervisia-symbolic

## D24: Flags, games and messaging

- [x] `actions/flag` (`actions/24/flag.svg`); aliases: flag-symbolic, view-calendar-holiday, view-calendar-holiday-symbolic
- [x] `actions/flag-black` (`actions/24/flag-black.svg`); aliases: flag-black-symbolic
- [x] `actions/flag-blue` (`actions/24/flag-blue.svg`); aliases: flag-blue-symbolic, services, services-symbolic
- [x] `actions/flag-green` (`actions/24/flag-green.svg`); aliases: flag-green-symbolic, routeplanning, routeplanning-symbolic
- [x] `actions/flag-red` (`actions/24/flag-red.svg`); aliases: flag-red-symbolic, kstars_flag, kstars_flag-symbolic
- [x] `actions/flag-yellow` (`actions/24/flag-yellow.svg`); aliases: flag-yellow-symbolic
- [x] `actions/games-config-board` (`actions/24/games-config-board.svg`); aliases: games-config-board-symbolic, grid-rectangular, grid-rectangular-symbolic
- [x] `actions/games-config-tiles` (`actions/24/games-config-tiles.svg`); aliases: games-config-tiles-symbolic
- [x] `actions/games-difficult` (`actions/24/games-difficult.svg`); aliases: games-difficult-symbolic
- [x] `actions/games-highscores` (`actions/24/games-highscores.svg`); aliases: games-highscores-symbolic
- [x] `actions/games-hint` (`actions/24/games-hint.svg`); aliases: games-hint-symbolic, im-jabber, im-jabber-symbolic
- [x] `actions/games-solve` (`actions/24/games-solve.svg`); aliases: games-solve-symbolic
- [x] `actions/im-aim` (`actions/24/im-aim.svg`); aliases: im-aim-symbolic
- [x] `actions/im-ban-kick-user` (`actions/24/im-ban-kick-user.svg`); aliases: im-ban-kick-user-symbolic
- [x] `actions/im-icq` (`actions/24/im-icq.svg`); aliases: im-icq-symbolic
- [x] `actions/im-identi.ca` (`actions/24/im-identi.ca.svg`); aliases: im-identi.ca-symbolic
- [x] `actions/im-kick-user` (`actions/24/im-kick-user.svg`); aliases: im-kick-user-symbolic
- [x] `actions/im-mastodon` (`actions/24/im-mastodon.svg`); aliases: im-mastodon-symbolic
- [x] `actions/im-matrix` (`actions/24/im-matrix.svg`); aliases: im-matrix-symbolic
- [x] `actions/im-msn` (`actions/24/im-msn.svg`); aliases: im-msn-symbolic
- [x] `actions/im-yahoo` (`actions/24/im-yahoo.svg`); aliases: im-yahoo-symbolic
- [x] `actions/irc-operator` (`actions/24/irc-operator.svg`); aliases: irc-operator-symbolic
- [x] `actions/irc-remove-operator` (`actions/24/irc-remove-operator.svg`); aliases: irc-remove-operator-symbolic
- [x] `actions/irc-unvoice` (`actions/24/irc-unvoice.svg`); aliases: irc-unvoice-symbolic
- [x] `actions/irc-voice` (`actions/24/irc-voice.svg`); aliases: irc-voice-symbolic
- [x] `actions/kmouth-phrase-new` (`actions/24/kmouth-phrase-new.svg`); aliases: kmouth-phrase-new-symbolic
- [x] `actions/kmouth-phrasebook` (`actions/24/kmouth-phrasebook.svg`); aliases: kmouth-phrasebook-symbolic, places/folder-comic, places/folder-comic-symbolic
- [x] `actions/kmouth-phresebook-new` (`actions/24/kmouth-phresebook-new.svg`); aliases: kmouth-phresebook-new-symbolic
- [x] `actions/sort-presence` (`actions/24/sort-presence.svg`); aliases: sort-presence-symbolic

## D25: Tables, cells and borders (1 of 2)

- [x] `actions/adjustcol` (`actions/16/adjustcol.svg`); aliases: adjustcol-symbolic
- [x] `actions/adjustrow` (`actions/16/adjustrow.svg`); aliases: adjustrow-symbolic
- [x] `actions/deletecell` (`actions/16/deletecell.svg`); aliases: delete_table, delete_table-symbolic, deletecell-symbolic
- [x] `actions/foreign_green` (`actions/16/foreign_green.svg`); aliases: foreign_green-symbolic
- [x] `actions/foreign_red` (`actions/16/foreign_red.svg`); aliases: foreign_red-symbolic
- [x] `actions/foreignkey_constraint` (`actions/24/foreignkey_constraint.svg`); aliases: foreignkey_constraint-symbolic
- [x] `actions/format-border-set-all` (`actions/24/format-border-set-all.svg`); aliases: format-border-set-all-symbolic, gnumeric-format-border-all, gnumeric-format-border-all-symbolic
- [x] `actions/format-border-set-bottom` (`actions/24/format-border-set-bottom.svg`); aliases: format-border-set-bottom-symbolic, gnumeric-format-border-bottom, gnumeric-format-border-bottom-symbolic
- [x] `actions/format-border-set-diagonal-bl-tr` (`actions/24/format-border-set-diagonal-bl-tr.svg`); aliases: format-border-set-diagonal-bl-tr-symbolic, gnumeric-format-border-diag, gnumeric-format-border-diag-symbolic
- [x] `actions/format-border-set-diagonal-tl-br` (`actions/24/format-border-set-diagonal-tl-br.svg`); aliases: format-border-set-diagonal-tl-br-symbolic, gnumeric-format-border-rev-diag, gnumeric-format-border-rev-diag-symbolic
- [x] `actions/format-border-set-external` (`actions/24/format-border-set-external.svg`); aliases: format-border-set-external-symbolic, gnumeric-format-border-outside, gnumeric-format-border-outside-symbolic
- [x] `actions/format-border-set-internal` (`actions/24/format-border-set-internal.svg`); aliases: format-border-set-internal-symbolic
- [x] `actions/format-border-set-internal-horizontal` (`actions/24/format-border-set-internal-horizontal.svg`); aliases: format-border-set-internal-horizontal-symbolic, gnumeric-format-border-inside-horiz, gnumeric-format-border-inside-horiz-symbolic
- [x] `actions/format-border-set-internal-vertical` (`actions/24/format-border-set-internal-vertical.svg`); aliases: format-border-set-internal-vertical-symbolic
- [x] `actions/format-border-set-left` (`actions/24/format-border-set-left.svg`); aliases: format-border-set-left-symbolic, gnumeric-format-border-left, gnumeric-format-border-left-symbolic
- [x] `actions/format-border-set-none` (`actions/24/format-border-set-none.svg`); aliases: format-border-set-none-symbolic, gnumeric-format-border-none, gnumeric-format-border-none-symbolic
- [x] `actions/format-border-set-right` (`actions/24/format-border-set-right.svg`); aliases: format-border-set-right-symbolic, gnumeric-format-border-right, gnumeric-format-border-right-symbolic
- [x] `actions/format-border-set-top` (`actions/24/format-border-set-top.svg`); aliases: format-border-set-top-symbolic, gnumeric-format-border-top, gnumeric-format-border-top-symbolic
- [x] `actions/gnumeric-autofilter-delete` (`actions/24/gnumeric-autofilter-delete.svg`); aliases: gnumeric-autofilter-delete-symbolic
- [x] `actions/gnumeric-autosum` (`actions/24/gnumeric-autosum.svg`); aliases: gnumeric-autosum-symbolic
- [x] `actions/gnumeric-bucket` (`actions/24/gnumeric-bucket.svg`); aliases: gnumeric-bucket-symbolic
- [x] `actions/gnumeric-cells-merge` (`actions/24/gnumeric-cells-merge.svg`); aliases: gnumeric-cells-merge-symbolic
- [x] `actions/gnumeric-column-size` (`actions/24/gnumeric-column-size.svg`); aliases: gnumeric-column-size-symbolic
- [x] `actions/gnumeric-component-insert-shaped` (`actions/24/gnumeric-component-insert-shaped.svg`); aliases: gnumeric-component-insert-shaped-symbolic
- [x] `actions/gnumeric-data-slicer` (`actions/24/gnumeric-data-slicer.svg`); aliases: gnumeric-data-slicer-symbolic
- [x] `actions/gnumeric-font` (`actions/24/gnumeric-font.svg`); aliases: font, font-symbolic, gnumeric-font-symbolic
- [x] `actions/gnumeric-format-accounting` (`actions/24/gnumeric-format-accounting.svg`); aliases: gnumeric-format-accounting-symbolic
- [x] `actions/gnumeric-format-border-double-bottom` (`actions/24/gnumeric-format-border-double-bottom.svg`); aliases: gnumeric-format-border-double-bottom-symbolic
- [x] `actions/gnumeric-format-border-thick-bottom` (`actions/24/gnumeric-format-border-thick-bottom.svg`); aliases: gnumeric-format-border-thick-bottom-symbolic
- [x] `actions/gnumeric-format-border-thick-outside` (`actions/24/gnumeric-format-border-thick-outside.svg`); aliases: gnumeric-format-border-thick-outside-symbolic
- [x] `actions/gnumeric-format-border-top-n-bottom` (`actions/24/gnumeric-format-border-top-n-bottom.svg`); aliases: gnumeric-format-border-top-n-bottom-symbolic
- [x] `actions/gnumeric-format-border-top-n-double-bottom` (`actions/24/gnumeric-format-border-top-n-double-bottom.svg`); aliases: gnumeric-format-border-top-n-double-bottom-symbolic
- [x] `actions/gnumeric-format-border-top-n-thick-bottom` (`actions/24/gnumeric-format-border-top-n-thick-bottom.svg`); aliases: gnumeric-format-border-top-n-thick-bottom-symbolic
- [x] `actions/gnumeric-format-halign-distributed` (`actions/32/gnumeric-format-halign-distributed.svg`); aliases: gnumeric-format-halign-distributed-symbolic
- [x] `actions/gnumeric-format-percentage` (`actions/24/gnumeric-format-percentage.svg`); aliases: gnumeric-format-percentage-symbolic

## D26: Tables, cells and borders (2 of 2)

- [x] `actions/gnumeric-format-precision-decrease` (`actions/24/gnumeric-format-precision-decrease.svg`); aliases: gnumeric-format-precision-decrease-symbolic
- [x] `actions/gnumeric-format-precision-increase` (`actions/24/gnumeric-format-precision-increase.svg`); aliases: gnumeric-format-precision-increase-symbolic
- [x] `actions/gnumeric-format-thousand-separator` (`actions/24/gnumeric-format-thousand-separator.svg`); aliases: gnumeric-format-thousand-separator-symbolic
- [x] `actions/gnumeric-format-valign-bottom` (`actions/32/gnumeric-format-valign-bottom.svg`); aliases: gnumeric-format-valign-bottom-symbolic
- [x] `actions/gnumeric-format-valign-center` (`actions/32/gnumeric-format-valign-center.svg`); aliases: gnumeric-format-valign-center-symbolic
- [x] `actions/gnumeric-format-valign-distributed` (`actions/32/gnumeric-format-valign-distributed.svg`); aliases: gnumeric-format-valign-distributed-symbolic
- [x] `actions/gnumeric-format-valign-justify` (`actions/32/gnumeric-format-valign-justify.svg`); aliases: gnumeric-format-valign-justify-symbolic
- [x] `actions/gnumeric-format-valign-top` (`actions/32/gnumeric-format-valign-top.svg`); aliases: gnumeric-format-valign-top-symbolic
- [x] `actions/gnumeric-formulaguru` (`actions/24/gnumeric-formulaguru.svg`); aliases: gnumeric-formulaguru-symbolic, gnumeric-pagesetup-hf-cell, gnumeric-pagesetup-hf-cell-symbolic
- [x] `actions/gnumeric-link-external` (`actions/24/gnumeric-link-external.svg`); aliases: gnumeric-link-external-symbolic
- [x] `actions/gnumeric-link-internal` (`actions/24/gnumeric-link-internal.svg`); aliases: gnumeric-link-internal-symbolic
- [x] `actions/gnumeric-link-url` (`actions/24/gnumeric-link-url.svg`); aliases: gnumeric-link-url-symbolic
- [x] `actions/gnumeric-object-arrow` (`actions/24/gnumeric-object-arrow.svg`); aliases: gnumeric-object-arrow-symbolic
- [x] `actions/gnumeric-object-button` (`actions/24/gnumeric-object-button.svg`); aliases: gnumeric-object-button-symbolic
- [x] `actions/gnumeric-object-checkbox` (`actions/24/gnumeric-object-checkbox.svg`); aliases: gnumeric-object-checkbox-symbolic
- [x] `actions/gnumeric-object-combo` (`actions/24/gnumeric-object-combo.svg`); aliases: gnumeric-object-combo-symbolic
- [x] `actions/gnumeric-object-ellipse` (`actions/24/gnumeric-object-ellipse.svg`); aliases: gnumeric-object-ellipse-symbolic
- [x] `actions/gnumeric-object-list` (`actions/24/gnumeric-object-list.svg`); aliases: gnumeric-object-list-symbolic
- [x] `actions/gnumeric-object-rectangle` (`actions/24/gnumeric-object-rectangle.svg`); aliases: gnumeric-object-rectangle-symbolic
- [x] `actions/gnumeric-object-scrollbar` (`actions/24/gnumeric-object-scrollbar.svg`); aliases: gnumeric-object-scrollbar-symbolic
- [x] `actions/gnumeric-object-spinbutton` (`actions/24/gnumeric-object-spinbutton.svg`); aliases: gnumeric-object-spinbutton-symbolic
- [x] `actions/gnumeric-pagesetup-hf-page` (`actions/24/gnumeric-pagesetup-hf-page.svg`); aliases: gnumeric-pagesetup-hf-page-symbolic
- [x] `actions/gnumeric-pagesetup-hf-pages` (`actions/24/gnumeric-pagesetup-hf-pages.svg`); aliases: gnumeric-pagesetup-hf-pages-symbolic
- [x] `actions/gnumeric-pivottable` (`actions/16/gnumeric-pivottable.svg`); aliases: gnumeric-pivottable-symbolic
- [x] `actions/gnumeric-protection-no` (`actions/24/gnumeric-protection-no.svg`); aliases: gnumeric-protection-no-symbolic
- [x] `actions/gnumeric-protection-yes` (`actions/24/gnumeric-protection-yes.svg`); aliases: gnumeric-protection-yes-symbolic
- [x] `actions/gnumeric-row-size` (`actions/24/gnumeric-row-size.svg`); aliases: gnumeric-row-size-symbolic
- [x] `actions/mergecell` (`actions/16/mergecell.svg`); aliases: mergecell-symbolic
- [x] `actions/mergecell-horizontal` (`actions/16/mergecell-horizontal.svg`); aliases: mergecell-horizontal-symbolic
- [x] `actions/mergecell-vertical` (`actions/16/mergecell-vertical.svg`); aliases: mergecell-vertical-symbolic
- [x] `actions/primarykey_constraint` (`actions/24/primarykey_constraint.svg`); aliases: primarykey_constraint-symbolic
- [x] `actions/resizecol` (`actions/16/resizecol.svg`); aliases: resizecol-symbolic
- [x] `actions/resizerow` (`actions/16/resizerow.svg`); aliases: resizerow-symbolic
- [x] `actions/unique_constraint` (`actions/24/unique_constraint.svg`); aliases: unique_constraint-symbolic

## D27: Charts and LabPlot

- [x] `actions/labplot-1x-zoom` (`actions/24/labplot-1x-zoom.svg`); aliases: labplot-1x-zoom-symbolic
- [x] `actions/labplot-2x-zoom` (`actions/24/labplot-2x-zoom.svg`); aliases: labplot-2x-zoom-symbolic
- [x] `actions/labplot-3x-zoom` (`actions/24/labplot-3x-zoom.svg`); aliases: labplot-3x-zoom-symbolic
- [x] `actions/labplot-4x-zoom` (`actions/24/labplot-4x-zoom.svg`); aliases: labplot-4x-zoom-symbolic
- [x] `actions/labplot-5x-zoom` (`actions/24/labplot-5x-zoom.svg`); aliases: labplot-5x-zoom-symbolic
- [x] `actions/labplot-TeX-logo` (`actions/24/labplot-TeX-logo.svg`); aliases: labplot-TeX-logo-symbolic, latex-config, latex-config-symbolic, texcompiler, texcompiler-symbolic
- [x] `actions/labplot-axis-horizontal` (`actions/24/labplot-axis-horizontal.svg`); aliases: labplot-axis-horizontal-symbolic
- [x] `actions/labplot-axis-vertical` (`actions/24/labplot-axis-vertical.svg`); aliases: labplot-axis-vertical-symbolic
- [x] `actions/labplot-editbreaklayout` (`actions/24/labplot-editbreaklayout.svg`); aliases: labplot-editbreaklayout-symbolic
- [x] `actions/labplot-editgrid` (`actions/24/labplot-editgrid.svg`); aliases: labplot-editgrid-symbolic, office-report, office-report-symbolic
- [x] `actions/labplot-edithlayout` (`actions/24/labplot-edithlayout.svg`); aliases: labplot-edithlayout-symbolic
- [x] `actions/labplot-editvlayout` (`actions/24/labplot-editvlayout.svg`); aliases: labplot-editvlayout-symbolic
- [x] `actions/labplot-matrix` (`actions/24/labplot-matrix.svg`); aliases: labplot-matrix-symbolic
- [x] `actions/labplot-matrix-new` (`actions/24/labplot-matrix-new.svg`); aliases: labplot-matrix-new-symbolic
- [x] `actions/labplot-plot-axis-points` (`actions/24/labplot-plot-axis-points.svg`); aliases: labplot-plot-axis-points-symbolic
- [x] `actions/labplot-shift-down-y` (`actions/24/labplot-shift-down-y.svg`); aliases: labplot-shift-down-y-symbolic
- [x] `actions/labplot-shift-left-x` (`actions/24/labplot-shift-left-x.svg`); aliases: labplot-shift-left-x-symbolic
- [x] `actions/labplot-shift-right-x` (`actions/24/labplot-shift-right-x.svg`); aliases: labplot-shift-right-x-symbolic
- [x] `actions/labplot-shift-up-y` (`actions/24/labplot-shift-up-y.svg`); aliases: labplot-shift-up-y-symbolic
- [x] `actions/labplot-workbook` (`actions/24/labplot-workbook.svg`); aliases: labplot-workbook-symbolic
- [x] `actions/labplot-workbook-new` (`actions/24/labplot-workbook-new.svg`); aliases: labplot-workbook-new-symbolic
- [x] `actions/labplot-worksheet` (`actions/24/labplot-worksheet.svg`); aliases: labplot-worksheet-symbolic
- [x] `actions/labplot-worksheet-new` (`actions/24/labplot-worksheet-new.svg`); aliases: labplot-worksheet-new-symbolic
- [x] `actions/labplot-xy-curve` (`actions/24/labplot-xy-curve.svg`); aliases: labplot-xy-curve-symbolic
- [x] `actions/labplot-xy-curve-segments` (`actions/24/labplot-xy-curve-segments.svg`); aliases: labplot-xy-curve-segments-symbolic
- [x] `actions/labplot-xy-equation-curve` (`actions/24/labplot-xy-equation-curve.svg`); aliases: labplot-xy-equation-curve-symbolic
- [x] `actions/labplot-xy-fit-curve` (`actions/24/labplot-xy-fit-curve.svg`); aliases: labplot-xy-fit-curve-symbolic
- [x] `actions/labplot-xy-fourier-filter-curve` (`actions/24/labplot-xy-fourier-filter-curve.svg`); aliases: labplot-xy-fourier-filter-curve-symbolic
- [x] `actions/labplot-xy-fourier-transform-curve` (`actions/24/labplot-xy-fourier-transform-curve.svg`); aliases: labplot-xy-fourier-transform-curve-symbolic
- [x] `actions/labplot-xy-interpolation-curve` (`actions/24/labplot-xy-interpolation-curve.svg`); aliases: labplot-xy-interpolation-curve-symbolic
- [x] `actions/labplot-xy-plot-four-axes` (`actions/24/labplot-xy-plot-four-axes.svg`); aliases: labplot-xy-plot-four-axes-symbolic
- [x] `actions/labplot-xy-plot-two-axes-centered` (`actions/24/labplot-xy-plot-two-axes-centered.svg`); aliases: labplot-xy-plot-two-axes-centered-symbolic
- [x] `actions/labplot-xy-plot-two-axes-centered-origin` (`actions/24/labplot-xy-plot-two-axes-centered-origin.svg`); aliases: labplot-xy-plot-two-axes-centered-origin-symbolic
- [x] `actions/labplot-xy-smoothing-curve` (`actions/24/labplot-xy-smoothing-curve.svg`); aliases: labplot-xy-smoothing-curve-symbolic
- [x] `actions/office-chart-area` (`actions/24/office-chart-area.svg`); aliases: office-chart-area-symbolic
- [x] `actions/office-chart-area-focus-peak-node` (`actions/24/office-chart-area-focus-peak-node.svg`); aliases: office-chart-area-focus-peak-node-symbolic
- [x] `actions/office-chart-area-percentage` (`actions/24/office-chart-area-percentage.svg`); aliases: office-chart-area-percentage-symbolic
- [x] `actions/office-chart-area-stacked` (`actions/24/office-chart-area-stacked.svg`); aliases: office-chart-area-stacked-symbolic
- [x] `actions/office-chart-bar` (`actions/24/office-chart-bar.svg`); aliases: office-chart-bar-symbolic
- [x] `actions/office-chart-bar-percentage` (`actions/24/office-chart-bar-percentage.svg`); aliases: office-chart-bar-percentage-symbolic
- [x] `actions/office-chart-bar-stacked` (`actions/24/office-chart-bar-stacked.svg`); aliases: office-chart-bar-stacked-symbolic
- [x] `actions/office-chart-line-forecast` (`actions/24/office-chart-line-forecast.svg`); aliases: office-chart-line-forecast-symbolic
- [x] `actions/office-chart-line-percentage` (`actions/24/office-chart-line-percentage.svg`); aliases: office-chart-line-percentage-symbolic
- [x] `actions/office-chart-line-stacked` (`actions/24/office-chart-line-stacked.svg`); aliases: office-chart-line-stacked-symbolic
- [x] `actions/office-chart-polar` (`actions/24/office-chart-polar.svg`); aliases: office-chart-polar-symbolic
- [x] `actions/office-chart-polar-stacked` (`actions/24/office-chart-polar-stacked.svg`); aliases: office-chart-polar-stacked-symbolic
- [x] `actions/office-chart-ring` (`actions/24/office-chart-ring.svg`); aliases: office-chart-ring-symbolic
- [x] `actions/office-chart-scatter` (`actions/24/office-chart-scatter.svg`); aliases: labplot-xy-curve-points, labplot-xy-curve-points-symbolic, office-chart-scatter-symbolic
- [x] `actions/view-object-histogram-linear` (`actions/24/view-object-histogram-linear.svg`); aliases: histogram-symbolic, view-object-histogram-linear-symbolic
- [x] `actions/view-object-histogram-logarithmic` (`actions/24/view-object-histogram-logarithmic.svg`); aliases: view-object-histogram-logarithmic-symbolic

## D28: Drawing tools and paint (1 of 2)

- [x] `actions/curve-connector` (`actions/24/curve-connector.svg`); aliases: curve-connector-symbolic
- [x] `actions/draw-arrow` (`actions/24/draw-arrow.svg`); aliases: draw-arrow-symbolic
- [x] `actions/draw-bezier-curves` (`actions/24/draw-bezier-curves.svg`); aliases: draw-bezier-curves-symbolic, path-mode-spiro, path-mode-spiro-symbolic, step_object_Rope, step_object_Rope-symbolic
- [x] `actions/draw-circle` (`actions/24/draw-circle.svg`); aliases: draw-circle-symbolic, math2, math2-symbolic, step_object_Particle, step_object_Particle-symbolic
- [x] `actions/draw-connector` (`actions/24/draw-connector.svg`); aliases: draw-connector-symbolic, step_object_Stick, step_object_Stick-symbolic, straight-connector, straight-connector-symbolic, x-shape-connection, x-shape-connection-symbolic
- [x] `actions/draw-cross` (`actions/24/draw-cross.svg`); aliases: cross-shape, cross-shape-symbolic, draw-cross-symbolic
- [x] `actions/draw-cuboid` (`actions/24/draw-cuboid.svg`); aliases: draw-cuboid-symbolic, shape-cuboid, shape-cuboid-symbolic
- [x] `actions/draw-donut` (`actions/24/draw-donut.svg`); aliases: draw-donut-symbolic
- [x] `actions/draw-ellipse` (`actions/24/draw-ellipse.svg`); aliases: draw-ellipse-symbolic, draw-ellipse-whole, draw-ellipse-whole-symbolic, ellipse-shape, ellipse-shape-symbolic, tool_ellipse, tool_ellipse-symbolic, usecase, usecase-symbolic
- [x] `actions/draw-ellipse-arc` (`actions/16/draw-ellipse-arc.svg`); aliases: draw-ellipse-arc-symbolic
- [x] `actions/draw-ellipse-segment` (`actions/16/draw-ellipse-segment.svg`); aliases: draw-ellipse-segment-symbolic
- [x] `actions/draw-eraser` (`actions/24/draw-eraser.svg`); aliases: draw-eraser-symbolic, tool_eraser, tool_eraser-symbolic
- [x] `actions/draw-halfcircle1` (`actions/24/draw-halfcircle1.svg`); aliases: draw-halfcircle1-symbolic
- [x] `actions/draw-halfcircle2` (`actions/24/draw-halfcircle2.svg`); aliases: draw-halfcircle2-symbolic
- [x] `actions/draw-halfcircle3` (`actions/24/draw-halfcircle3.svg`); aliases: draw-halfcircle3-symbolic
- [x] `actions/draw-halfcircle4` (`actions/24/draw-halfcircle4.svg`); aliases: draw-halfcircle4-symbolic
- [x] `actions/draw-highlight` (`actions/24/draw-highlight.svg`); aliases: draw-highlight-symbolic
- [x] `actions/draw-line` (`actions/24/draw-line.svg`); aliases: draw-line-symbolic, tool_line, tool_line-symbolic
- [x] `actions/draw-number` (`actions/24/draw-number.svg`); aliases: draw-number-symbolic
- [x] `actions/draw-polygon` (`actions/24/draw-polygon.svg`); aliases: draw-polygon-symbolic, pentagon-shape, pentagon-shape-symbolic
- [x] `actions/draw-polygon-star` (`actions/24/draw-polygon-star.svg`); aliases: draw-polygon-star-symbolic
- [x] `actions/draw-polyline` (`actions/24/draw-polyline.svg`); aliases: draw-polyline-symbolic, step_object_Polygon, step_object_Polygon-symbolic, tool_polyline, tool_polyline-symbolic
- [x] `actions/draw-rectangle-rounded` (`actions/24/draw-rectangle-rounded.svg`); aliases: draw-rectangle-rounded-symbolic, tool_rounded_rectangle, tool_rounded_rectangle-symbolic
- [x] `actions/draw-spiral` (`actions/24/draw-spiral.svg`); aliases: distortionfx, distortionfx-symbolic, draw-spiral-symbolic, spiral-shape, spiral-shape-symbolic
- [x] `actions/draw-square-inverted-corners` (`actions/24/draw-square-inverted-corners.svg`); aliases: draw-square-inverted-corners-symbolic
- [x] `actions/draw-star` (`actions/24/draw-star.svg`); aliases: draw-star-symbolic, kstars_catalog, kstars_catalog-symbolic, star-shape, star-shape-symbolic, view-media-favorite, view-media-favorite-symbolic
- [x] `actions/draw-text` (`actions/24/draw-text.svg`); aliases: draw-text-symbolic, text-convert-to-regular, text-convert-to-regular-symbolic
- [x] `actions/draw-triangle` (`actions/24/draw-triangle.svg`); aliases: draw-triangle-symbolic
- [x] `actions/draw-triangle1` (`actions/24/draw-triangle1.svg`); aliases: draw-triangle1-symbolic
- [x] `actions/draw-triangle2` (`actions/24/draw-triangle2.svg`); aliases: draw-triangle2-symbolic
- [x] `actions/draw-triangle3` (`actions/24/draw-triangle3.svg`); aliases: draw-triangle3-symbolic
- [x] `actions/draw-triangle4` (`actions/24/draw-triangle4.svg`); aliases: draw-triangle4-symbolic
- [x] `actions/draw-watercolor` (`actions/24/draw-watercolor.svg`); aliases: draw-watercolor-symbolic
- [x] `actions/fill-rule-even-odd` (`actions/16/fill-rule-even-odd.svg`); aliases: fill-rule-even-odd-symbolic
- [x] `actions/fill-rule-nonzero` (`actions/16/fill-rule-nonzero.svg`); aliases: fill-rule-nonzero-symbolic
- [x] `actions/flower-shape` (`actions/24/flower-shape.svg`); aliases: flower-shape-symbolic
- [x] `actions/hexagon-shape` (`actions/24/hexagon-shape.svg`); aliases: hexagon-shape-symbolic

## D29: Drawing tools and paint (2 of 2)

- [x] `actions/layer-bottom` (`actions/16/layer-bottom.svg`); aliases: layer-bottom-symbolic
- [x] `actions/layer-delete` (`actions/16/layer-delete.svg`); aliases: layer-delete-symbolic
- [x] `actions/layer-duplicate` (`actions/16/layer-duplicate.svg`); aliases: layer-duplicate-symbolic
- [x] `actions/layer-lower` (`actions/16/layer-lower.svg`); aliases: layer-lower-symbolic
- [x] `actions/layer-new` (`actions/16/layer-new.svg`); aliases: layer-new-symbolic
- [x] `actions/layer-next` (`actions/16/layer-next.svg`); aliases: layer-next-symbolic
- [x] `actions/layer-previous` (`actions/16/layer-previous.svg`); aliases: layer-previous-symbolic
- [x] `actions/layer-raise` (`actions/16/layer-raise.svg`); aliases: layer-raise-symbolic
- [x] `actions/layer-top` (`actions/16/layer-top.svg`); aliases: layer-top-symbolic
- [x] `actions/layer-visible-off` (`actions/24/layer-visible-off.svg`); aliases: layer-visible-off-symbolic, object-hidden, object-hidden-symbolic
- [x] `actions/layer-visible-on` (`actions/24/layer-visible-on.svg`); aliases: layer-visible-on-symbolic, object-visible, object-visible-symbolic
- [x] `actions/lines-connector` (`actions/24/lines-connector.svg`); aliases: lines-connector-symbolic
- [x] `actions/mask-alpha` (`actions/24/mask-alpha.svg`)
- [x] `actions/mask-invert` (`actions/24/mask-invert.svg`)
- [x] `actions/mask-luma` (`actions/24/mask-luma.svg`)
- [x] `actions/paint-gradient-conic` (`actions/24/paint-gradient-conic.svg`); aliases: paint-gradient-conic-symbolic
- [x] `actions/paint-gradient-linear` (`actions/16/paint-gradient-linear.svg`); aliases: object-fill, object-fill-symbolic, paint-gradient-linear-symbolic
- [x] `actions/paint-gradient-radial` (`actions/16/paint-gradient-radial.svg`); aliases: paint-gradient-radial-symbolic
- [x] `actions/paint-pattern` (`actions/16/paint-pattern.svg`); aliases: paint-pattern-symbolic, pattern, pattern-symbolic
- [x] `actions/paint-solid` (`actions/16/paint-solid.svg`); aliases: paint-solid-symbolic
- [x] `actions/paint-swatch` (`actions/16/paint-swatch.svg`); aliases: paint-swatch-symbolic
- [x] `actions/paint-unknown` (`actions/16/paint-unknown.svg`); aliases: paint-unknown-symbolic
- [x] `actions/shapes` (`actions/24/shapes.svg`); aliases: shape-choose, shape-choose-symbolic, shapes-symbolic
- [x] `actions/standard-connector` (`actions/24/standard-connector.svg`); aliases: standard-connector-symbolic
- [x] `actions/stroke-cap-butt` (`actions/24/stroke-cap-butt.svg`); aliases: stroke-cap-butt-symbolic
- [x] `actions/stroke-cap-round` (`actions/24/stroke-cap-round.svg`); aliases: stroke-cap-round-symbolic
- [x] `actions/stroke-cap-square` (`actions/24/stroke-cap-square.svg`); aliases: stroke-cap-square-symbolic
- [x] `actions/stroke-join-bevel` (`actions/24/stroke-join-bevel.svg`); aliases: stroke-cap-bevel, stroke-cap-bevel-symbolic, stroke-join-bevel-symbolic
- [x] `actions/stroke-join-miter` (`actions/24/stroke-join-miter.svg`); aliases: stroke-cap-miter, stroke-cap-miter-symbolic, stroke-join-miter-symbolic
- [x] `actions/stroke-join-round` (`actions/24/stroke-join-round.svg`); aliases: stroke-join-round-symbolic
- [x] `actions/stroke-to-path` (`actions/24/stroke-to-path.svg`); aliases: stroke-to-path-symbolic
- [x] `actions/tool-measure` (`actions/24/tool-measure.svg`); aliases: kruler-north, kruler-north-symbolic, measure, measure-symbolic, tool-measure-symbolic
- [x] `actions/tool-spray` (`actions/24/tool-spray.svg`); aliases: step_object_Gas, step_object_Gas-symbolic, step_object_GasParticle, step_object_GasParticle-symbolic, tool-spray-symbolic, tool_spraycan, tool_spraycan-symbolic
- [x] `actions/tool-tweak` (`actions/24/tool-tweak.svg`); aliases: tool-tweak-symbolic
- [x] `actions/tool_color_eraser` (`actions/24/tool_color_eraser.svg`); aliases: tool_color_eraser-symbolic
- [x] `actions/tool_curve` (`actions/24/tool_curve.svg`); aliases: tool_curve-symbolic
- [x] `actions/tool_polygon` (`actions/24/tool_polygon.svg`); aliases: tool_polygon-symbolic

## D30: Vector nodes, paths and objects (1 of 2)

- [x] `actions/bitmap-trace` (`actions/16/bitmap-trace.svg`); aliases: bitmap-trace-symbolic
- [x] `actions/exchange-positions` (`actions/24/exchange-positions.svg`); aliases: exchange-positions-symbolic
- [x] `actions/exchange-positions-clockwise` (`actions/24/exchange-positions-clockwise.svg`); aliases: exchange-positions-clockwise-symbolic
- [x] `actions/exchange-positions-zorder` (`actions/24/exchange-positions-zorder.svg`); aliases: exchange-positions-zorder-symbolic
- [x] `actions/format-add-node` (`actions/24/format-add-node.svg`); aliases: format-add-node-symbolic, node-add, node-add-symbolic, polygon-add-nodes, polygon-add-nodes-symbolic
- [x] `actions/format-break-node` (`actions/24/format-break-node.svg`); aliases: format-break-node-symbolic, node-break, node-break-symbolic
- [x] `actions/format-connect-node` (`actions/24/format-connect-node.svg`); aliases: format-connect-node-symbolic, node-join-segment, node-join-segment-symbolic
- [x] `actions/format-convert-to-path` (`actions/24/format-convert-to-path.svg`); aliases: format-convert-to-path-symbolic
- [x] `actions/format-disconnect-node` (`actions/24/format-disconnect-node.svg`); aliases: format-disconnect-node-symbolic, node-delete-segment, node-delete-segment-symbolic
- [x] `actions/format-insert-node` (`actions/24/format-insert-node.svg`); aliases: format-insert-node-symbolic
- [x] `actions/format-join-node` (`actions/24/format-join-node.svg`); aliases: format-join-node-symbolic, node-join, node-join-symbolic, polygon-merge-nodes, polygon-merge-nodes-symbolic
- [x] `actions/format-node-corner` (`actions/24/format-node-corner.svg`); aliases: format-node-corner-symbolic
- [x] `actions/format-node-curve` (`actions/24/format-node-curve.svg`); aliases: format-node-curve-symbolic
- [x] `actions/format-node-line` (`actions/24/format-node-line.svg`); aliases: format-node-line-symbolic
- [x] `actions/format-node-smooth` (`actions/24/format-node-smooth.svg`); aliases: format-node-smooth-symbolic
- [x] `actions/format-node-symmetric` (`actions/24/format-node-symmetric.svg`); aliases: format-node-symmetric-symbolic
- [x] `actions/format-remove-node` (`actions/24/format-remove-node.svg`); aliases: format-remove-node-symbolic, node-delete, node-delete-symbolic
- [x] `actions/format-segment-curve` (`actions/24/format-segment-curve.svg`); aliases: format-segment-curve-symbolic
- [x] `actions/format-segment-line` (`actions/24/format-segment-line.svg`); aliases: format-segment-line-symbolic
- [x] `actions/grid-axonometric` (`actions/16/grid-axonometric.svg`); aliases: grid-axonometric-symbolic
- [x] `actions/join` (`actions/24/join.svg`); aliases: join-symbolic
- [x] `actions/node` (`actions/24/node.svg`); aliases: node-symbolic
- [x] `actions/node-segment-curve` (`actions/24/node-segment-curve.svg`); aliases: node-segment-curve-symbolic
- [x] `actions/node-segment-line` (`actions/24/node-segment-line.svg`); aliases: node-segment-line-symbolic
- [x] `actions/node-transform` (`actions/24/node-transform.svg`); aliases: node-transform-symbolic
- [x] `actions/node-type-auto-smooth` (`actions/24/node-type-auto-smooth.svg`); aliases: node-type-auto-smooth-symbolic
- [x] `actions/node-type-cusp` (`actions/24/node-type-cusp.svg`); aliases: node-type-cusp-symbolic
- [x] `actions/node-type-smooth` (`actions/24/node-type-smooth.svg`); aliases: node-type-smooth-symbolic
- [x] `actions/node-type-symmetric` (`actions/24/node-type-symmetric.svg`); aliases: node-type-symmetric-symbolic
- [x] `actions/object-columns` (`actions/24/object-columns.svg`); aliases: object-columns-symbolic
- [x] `actions/object-flip-horizontal` (`actions/24/object-flip-horizontal.svg`); aliases: image-flip-horizontal-symbolic, object-flip-horizontal-symbolic
- [x] `actions/object-flip-vertical` (`actions/24/object-flip-vertical.svg`); aliases: image-flip-vertical-symbolic, object-flip-vertical-symbolic
- [x] `actions/object-group` (`actions/24/object-group.svg`); aliases: gnumeric-group, gnumeric-group-symbolic, object, object-group-calligra, object-group-calligra-symbolic, object-group-symbolic, object-symbolic
- [x] `actions/object-height` (`actions/24/object-height.svg`); aliases: object-height-symbolic
- [x] `actions/object-order-back` (`actions/32/object-order-back.svg`); aliases: object-order-back-calligra, object-order-back-calligra-symbolic, object-order-back-symbolic, selection-bottom, selection-bottom-symbolic
- [x] `actions/object-order-front` (`actions/32/object-order-front.svg`); aliases: object-order-front-calligra, object-order-front-calligra-symbolic, object-order-front-symbolic, selection-top, selection-top-symbolic
- [x] `actions/object-order-lower` (`actions/32/object-order-lower.svg`); aliases: object-order-lower-calligra, object-order-lower-calligra-symbolic, object-order-lower-symbolic, selection-lower, selection-lower-symbolic

## D31: Vector nodes, paths and objects (2 of 2)

- [x] `actions/object-order-raise` (`actions/32/object-order-raise.svg`); aliases: object-order-raise-calligra, object-order-raise-calligra-symbolic, object-order-raise-symbolic, selection-raise, selection-raise-symbolic
- [x] `actions/object-rows` (`actions/24/object-rows.svg`); aliases: object-rows-symbolic
- [x] `actions/object-stroke-style` (`actions/16/object-stroke-style.svg`); aliases: object-stroke-style-symbolic
- [x] `actions/object-to-path` (`actions/24/object-to-path.svg`); aliases: object-to-path-symbolic
- [x] `actions/object-ungroup` (`actions/24/object-ungroup.svg`); aliases: gnumeric-ungroup, gnumeric-ungroup-symbolic, object-ungroup-calligra, object-ungroup-calligra-symbolic, object-ungroup-symbolic
- [x] `actions/object-width` (`actions/24/object-width.svg`); aliases: object-width-symbolic
- [x] `actions/path-break-apart` (`actions/16/path-break-apart.svg`); aliases: path-break-apart-symbolic
- [x] `actions/path-clip-edit` (`actions/24/path-clip-edit.svg`); aliases: path-clip-edit-symbolic
- [x] `actions/path-combine` (`actions/16/path-combine.svg`); aliases: path-combine-symbolic
- [x] `actions/path-cut` (`actions/16/path-cut.svg`); aliases: path-cut-symbolic
- [x] `actions/path-difference` (`actions/16/path-difference.svg`); aliases: path-difference-symbolic
- [x] `actions/path-division` (`actions/16/path-division.svg`); aliases: path-division-symbolic
- [x] `actions/path-effect-parameter-next` (`actions/24/path-effect-parameter-next.svg`); aliases: path-effect-parameter-next-symbolic
- [x] `actions/path-exclusion` (`actions/16/path-exclusion.svg`); aliases: path-exclusion-symbolic
- [x] `actions/path-inset` (`actions/16/path-inset.svg`); aliases: path-inset-symbolic
- [x] `actions/path-intersection` (`actions/16/path-intersection.svg`); aliases: path-intersection-symbolic
- [x] `actions/path-mask-edit` (`actions/24/path-mask-edit.svg`); aliases: highlight-pointer-spot, highlight-pointer-spot-symbolic, path-mask-edit-symbolic
- [x] `actions/path-mode-polyline` (`actions/24/path-mode-polyline.svg`); aliases: path-mode-polyline-symbolic
- [x] `actions/path-mode-polyline-paraxial` (`actions/24/path-mode-polyline-paraxial.svg`); aliases: path-mode-polyline-paraxial-symbolic
- [x] `actions/path-offset-dynamic` (`actions/16/path-offset-dynamic.svg`); aliases: path-offset-dynamic-symbolic
- [x] `actions/path-offset-linked` (`actions/16/path-offset-linked.svg`); aliases: path-offset-linked-symbolic
- [x] `actions/path-outset` (`actions/16/path-outset.svg`); aliases: path-outset-symbolic
- [x] `actions/path-reverse` (`actions/24/path-reverse.svg`); aliases: path-reverse-symbolic
- [x] `actions/path-simplify` (`actions/24/path-simplify.svg`); aliases: path-simplify-symbolic
- [x] `actions/path-union` (`actions/16/path-union.svg`); aliases: path-union-symbolic
- [x] `actions/pathshape` (`actions/24/pathshape.svg`); aliases: pathshape-symbolic
- [x] `actions/rectangle-make-corners-sharp` (`actions/16/rectangle-make-corners-sharp.svg`); aliases: rectangle-make-corners-sharp-symbolic
- [x] `actions/selection-end-symbolic` (`actions/16/selection-end-symbolic.svg`); aliases: selection-start-symbolic-rtl
- [x] `actions/selection-move-to-layer-above` (`actions/16/selection-move-to-layer-above.svg`); aliases: selection-move-to-layer-above-symbolic
- [x] `actions/selection-move-to-layer-below` (`actions/16/selection-move-to-layer-below.svg`); aliases: selection-move-to-layer-below-symbolic
- [x] `actions/selection-start-symbolic` (`actions/16/selection-start-symbolic.svg`); aliases: selection-end-symbolic-rtl
- [x] `actions/show-all-effects` (`actions/24/show-all-effects.svg`); aliases: show-all-effects-symbolic
- [x] `actions/show-gpu-effects` (`actions/24/show-gpu-effects.svg`); aliases: show-gpu-effects-symbolic
- [x] `actions/show-guides` (`actions/16/show-guides.svg`); aliases: show-guides-symbolic
- [x] `actions/show-node-handles` (`actions/24/show-node-handles.svg`); aliases: show-node-handles-symbolic
- [x] `actions/show-path-outline` (`actions/24/show-path-outline.svg`); aliases: show-path-outline-symbolic

## D32: Alignment, distribution, snapping and transforms (1 of 2)

- [x] `actions/align-none` (`actions/24/align-none.svg`); aliases: align-none-symbolic
- [x] `actions/distribute-graph` (`actions/24/distribute-graph.svg`); aliases: distribute-graph-symbolic
- [x] `actions/distribute-graph-directed` (`actions/24/distribute-graph-directed.svg`); aliases: distribute-graph-directed-symbolic
- [x] `actions/distribute-horizontal` (`actions/24/distribute-horizontal.svg`); aliases: distribute-horizontal-gaps, distribute-horizontal-gaps-symbolic, distribute-horizontal-symbolic, distribute-horizontal-x, distribute-horizontal-x-symbolic
- [x] `actions/distribute-horizontal-baseline` (`actions/24/distribute-horizontal-baseline.svg`); aliases: distribute-horizontal-baseline-symbolic
- [x] `actions/distribute-horizontal-center` (`actions/24/distribute-horizontal-center.svg`); aliases: distribute-horizontal-center-symbolic
- [x] `actions/distribute-horizontal-equal` (`actions/24/distribute-horizontal-equal.svg`); aliases: distribute-horizontal-equal-symbolic
- [x] `actions/distribute-horizontal-left` (`actions/24/distribute-horizontal-left.svg`); aliases: distribute-horizontal-left-symbolic
- [x] `actions/distribute-horizontal-margin` (`actions/24/distribute-horizontal-margin.svg`); aliases: distribute-horizontal-margin-symbolic
- [x] `actions/distribute-horizontal-node` (`actions/24/distribute-horizontal-node.svg`); aliases: distribute-horizontal-node-symbolic
- [x] `actions/distribute-horizontal-page` (`actions/24/distribute-horizontal-page.svg`); aliases: distribute-horizontal-page-symbolic
- [x] `actions/distribute-horizontal-right` (`actions/24/distribute-horizontal-right.svg`); aliases: distribute-horizontal-right-symbolic
- [x] `actions/distribute-randomize` (`actions/24/distribute-randomize.svg`); aliases: distribute-randomize-symbolic
- [x] `actions/distribute-remove-overlaps` (`actions/24/distribute-remove-overlaps.svg`); aliases: distribute-remove-overlaps-symbolic
- [x] `actions/distribute-unclump` (`actions/24/distribute-unclump.svg`); aliases: distribute-unclump-symbolic
- [x] `actions/distribute-vertical` (`actions/24/distribute-vertical.svg`); aliases: distribute-vertical-gaps, distribute-vertical-gaps-symbolic, distribute-vertical-symbolic, distribute-vertical-y, distribute-vertical-y-symbolic
- [x] `actions/distribute-vertical-baseline` (`actions/24/distribute-vertical-baseline.svg`); aliases: distribute-vertical-baseline-symbolic
- [x] `actions/distribute-vertical-bottom` (`actions/24/distribute-vertical-bottom.svg`); aliases: distribute-vertical-bottom-symbolic
- [x] `actions/distribute-vertical-center` (`actions/24/distribute-vertical-center.svg`); aliases: distribute-vertical-center-symbolic
- [x] `actions/distribute-vertical-equal` (`actions/24/distribute-vertical-equal.svg`); aliases: distribute-vertical-equal-symbolic
- [x] `actions/distribute-vertical-margin` (`actions/24/distribute-vertical-margin.svg`); aliases: distribute-vertical-margin-symbolic
- [x] `actions/distribute-vertical-node` (`actions/24/distribute-vertical-node.svg`); aliases: distribute-vertical-node-symbolic
- [x] `actions/distribute-vertical-page` (`actions/24/distribute-vertical-page.svg`); aliases: distribute-vertical-page-symbolic
- [x] `actions/distribute-vertical-top` (`actions/24/distribute-vertical-top.svg`); aliases: distribute-vertical-top-symbolic
- [x] `actions/escape-direction-all` (`actions/24/escape-direction-all.svg`); aliases: escape-direction-all-symbolic
- [x] `actions/escape-direction-down` (`actions/24/escape-direction-down.svg`); aliases: escape-direction-down-symbolic
- [x] `actions/escape-direction-horizontal` (`actions/24/escape-direction-horizontal.svg`); aliases: escape-direction-horizontal-symbolic
- [x] `actions/escape-direction-left` (`actions/24/escape-direction-left.svg`); aliases: escape-direction-left-symbolic
- [x] `actions/escape-direction-right` (`actions/24/escape-direction-right.svg`); aliases: escape-direction-right-symbolic
- [x] `actions/escape-direction-up` (`actions/24/escape-direction-up.svg`); aliases: escape-direction-up-symbolic
- [x] `actions/escape-direction-vertical` (`actions/24/escape-direction-vertical.svg`); aliases: escape-direction-vertical-symbolic
- [x] `actions/snap` (`actions/24/snap.svg`); aliases: snap-symbolic
- [x] `actions/snap-angle` (`actions/24/snap-angle.svg`); aliases: snap-angle-symbolic
- [x] `actions/snap-bounding-box-center` (`actions/24/snap-bounding-box-center.svg`); aliases: snap-bounding-box-center-symbolic
- [x] `actions/snap-bounding-box-corners` (`actions/24/snap-bounding-box-corners.svg`); aliases: snap-bounding-box-corners-symbolic
- [x] `actions/snap-bounding-box-edges` (`actions/24/snap-bounding-box-edges.svg`); aliases: snap-bounding-box, snap-bounding-box-edges-symbolic, snap-bounding-box-symbolic

## D33: Alignment, distribution, snapping and transforms (2 of 2)

- [x] `actions/snap-bounding-box-midpoints` (`actions/24/snap-bounding-box-midpoints.svg`); aliases: snap-bounding-box-midpoints-symbolic
- [x] `actions/snap-extension` (`actions/24/snap-extension.svg`); aliases: snap-extension-symbolic
- [x] `actions/snap-grid-guide-intersections` (`actions/24/snap-grid-guide-intersections.svg`); aliases: snap-grid-guide-intersections-symbolic
- [x] `actions/snap-guideline` (`actions/24/snap-guideline.svg`); aliases: guides, guides-symbolic, snap-guideline-symbolic
- [x] `actions/snap-intersection` (`actions/24/snap-intersection.svg`); aliases: snap-intersection-symbolic
- [x] `actions/snap-node` (`actions/24/snap-node.svg`); aliases: snap-node-symbolic
- [x] `actions/snap-nodes-center` (`actions/24/snap-nodes-center.svg`); aliases: snap-nodes-center-symbolic
- [x] `actions/snap-nodes-cusp` (`actions/24/snap-nodes-cusp.svg`); aliases: snap-nodes-cusp-symbolic
- [x] `actions/snap-nodes-intersection` (`actions/24/snap-nodes-intersection.svg`); aliases: snap-nodes-intersection-symbolic
- [x] `actions/snap-nodes-midpoint` (`actions/24/snap-nodes-midpoint.svg`); aliases: snap-nodes-midpoint-symbolic
- [x] `actions/snap-nodes-path` (`actions/24/snap-nodes-path.svg`); aliases: snap-nodes-path-symbolic
- [x] `actions/snap-nodes-rotation-center` (`actions/24/snap-nodes-rotation-center.svg`); aliases: snap-nodes-rotation-center-symbolic
- [x] `actions/snap-nodes-smooth` (`actions/24/snap-nodes-smooth.svg`); aliases: snap-nodes-smooth-symbolic
- [x] `actions/snap-orthogonal` (`actions/24/snap-orthogonal.svg`); aliases: snap-orthogonal-symbolic
- [x] `actions/snap-page` (`actions/24/snap-page.svg`); aliases: snap-page-symbolic, tool_pagelayout, tool_pagelayout-symbolic, view-pages-single, view-pages-single-symbolic
- [x] `actions/snap-text-baseline` (`actions/24/snap-text-baseline.svg`); aliases: snap-text-baseline-symbolic
- [x] `actions/transform-affect-gradient` (`actions/16/transform-affect-gradient.svg`); aliases: transform-affect-gradient-symbolic
- [x] `actions/transform-affect-pattern` (`actions/16/transform-affect-pattern.svg`); aliases: transform-affect-pattern-symbolic
- [x] `actions/transform-affect-rounded-corners` (`actions/16/transform-affect-rounded-corners.svg`); aliases: transform-affect-rounded-corners-symbolic
- [x] `actions/transform-affect-stroke` (`actions/16/transform-affect-stroke.svg`); aliases: transform-affect-stroke-symbolic
- [x] `actions/transform-browse` (`actions/24/transform-browse.svg`); aliases: hand, hand-symbolic, transform-browse-symbolic
- [x] `actions/transform-crop` (`actions/24/transform-crop.svg`); aliases: image-crop-symbolic, ratiocrop, ratiocrop-symbolic, transform-crop-symbolic
- [x] `actions/transform-crop-and-resize` (`actions/24/transform-crop-and-resize.svg`); aliases: transform-crop-and-resize-symbolic
- [x] `actions/transform-move` (`actions/24/transform-move.svg`); aliases: image-navigator-symbolic, labplot-transform-move, labplot-transform-move-symbolic, transform-move-symbolic
- [x] `actions/transform-move-horizontal` (`actions/24/transform-move-horizontal.svg`); aliases: transform-move-horizontal-symbolic
- [x] `actions/transform-move-vertical` (`actions/24/transform-move-vertical.svg`); aliases: transform-move-vertical-symbolic
- [x] `actions/transform-rotate` (`actions/24/transform-rotate.svg`); aliases: freerotation, freerotation-symbolic, image-rotate-symbolic, transform-rotate-symbolic
- [x] `actions/transform-scale` (`actions/24/transform-scale.svg`); aliases: dialog-transform, dialog-transform-symbolic, image-resize-symbolic, transform-scale-symbolic
- [x] `actions/transform-scale-textbox-points` (`actions/24/transform-scale-textbox-points.svg`); aliases: transform-scale-textbox-points-symbolic
- [x] `actions/transform-shear-down` (`actions/24/transform-shear-down.svg`); aliases: transform-shear-down-symbolic
- [x] `actions/transform-shear-left` (`actions/24/transform-shear-left.svg`); aliases: shear, shear-symbolic, transform-shear-left-symbolic, transform-skew-horizontal, transform-skew-horizontal-symbolic
- [x] `actions/transform-shear-right` (`actions/24/transform-shear-right.svg`); aliases: transform-shear-right-symbolic
- [x] `actions/transform-shear-up` (`actions/24/transform-shear-up.svg`); aliases: transform-shear-up-symbolic, transform-skew-vertical, transform-skew-vertical-symbolic
- [x] `actions/trim-margins` (`actions/32/trim-margins.svg`); aliases: trim-margins-symbolic
- [x] `actions/trim-to-selection` (`actions/32/trim-to-selection.svg`); aliases: trim-to-selection-symbolic

## D34: Photo and image effects

- [x] `actions/antivignetting` (`actions/24/antivignetting.svg`); aliases: antivignetting-symbolic
- [x] `actions/blur` (`actions/24/blur.svg`); aliases: blur-symbolic; **same-named SVG exists:** `icons-svg/actions/draw/blur.svg`
- [x] `actions/boost` (`actions/24/boost.svg`); aliases: boost-symbolic, retweet, retweet-symbolic
- [x] `actions/boost-boosted` (`actions/24/boost-boosted.svg`); aliases: boost-boosted-symbolic
- [x] `actions/color-picker-black` (`actions/32/color-picker-black.svg`); aliases: color-picker-black-symbolic; **same-named SVG exists:** `icons-svg/actions/draw/color-picker-black.svg`
- [x] `actions/colors-luma` (`actions/32/colors-luma.svg`); aliases: colors-luma-symbolic
- [x] `actions/depth16to8` (`actions/24/depth16to8.svg`); aliases: depth16to8-symbolic
- [x] `actions/depth8to16` (`actions/24/depth8to16.svg`); aliases: depth8to16-symbolic
- [x] `actions/embosstool` (`actions/24/embosstool.svg`); aliases: embosstool-symbolic
- [x] `actions/filmgrain` (`actions/24/filmgrain.svg`); aliases: filmgrain-symbolic
- [x] `actions/flash` (`actions/32/flash.svg`); aliases: flash-symbolic
- [x] `actions/hotpixels` (`actions/24/hotpixels.svg`); aliases: hotpixels-symbolic
- [x] `actions/lensautofix` (`actions/24/lensautofix.svg`); aliases: lensautofix-symbolic
- [x] `actions/lensdistortion` (`actions/24/lensdistortion.svg`); aliases: lensdistortion-symbolic
- [x] `actions/lighttable` (`actions/24/lighttable.svg`); aliases: lighttable-symbolic
- [x] `actions/linear` (`actions/24/linear.svg`); aliases: linear-symbolic
- [x] `actions/noisereduction` (`actions/24/noisereduction.svg`); aliases: noisereduction-symbolic
- [x] `actions/oilpaint` (`actions/24/oilpaint.svg`); aliases: oilpaint-symbolic
- [x] `actions/overexposure` (`actions/24/overexposure.svg`); aliases: overexposure-symbolic, step_object_Tracer, step_object_Tracer-symbolic
- [x] `actions/perspective` (`actions/24/perspective.svg`); aliases: perspective-symbolic
- [x] `actions/pixelart-trace` (`actions/16/pixelart-trace.svg`); aliases: pixelart-trace-symbolic
- [x] `actions/pixelate` (`actions/24/pixelate.svg`); aliases: pixelate-symbolic
- [x] `actions/preview-add-zone` (`actions/24/preview-add-zone.svg`); aliases: preview-add-zone-symbolic
- [x] `actions/preview-remove-all` (`actions/24/preview-remove-all.svg`); aliases: preview-remove-all-symbolic
- [x] `actions/preview-remove-zone` (`actions/24/preview-remove-zone.svg`); aliases: preview-remove-zone-symbolic
- [x] `actions/preview-render-off` (`actions/24/preview-render-off.svg`); aliases: preview-render-off-symbolic
- [x] `actions/preview-render-on` (`actions/24/preview-render-on.svg`); aliases: preview-render-on-symbolic
- [x] `actions/raindrop` (`actions/24/raindrop.svg`); aliases: raindrop-symbolic
- [x] `actions/redeyes` (`actions/24/redeyes.svg`); aliases: image-red-eye-symbolic, redeyes-symbolic
- [x] `actions/restoration` (`actions/24/restoration.svg`); aliases: restoration-symbolic
- [x] `actions/sharpenimage` (`actions/24/sharpenimage.svg`); aliases: sharpenimage-symbolic
- [x] `actions/smooth` (`actions/24/smooth.svg`); aliases: smooth-symbolic
- [x] `actions/texture` (`actions/24/texture.svg`); aliases: texture-symbolic
- [x] `actions/underexposure` (`actions/24/underexposure.svg`); aliases: underexposure-symbolic
- [x] `actions/whitebalance` (`actions/24/whitebalance.svg`); aliases: whitebalance-symbolic

## D35: Kdenlive, timeline and keyframes

- [x] `actions/kdenlive-add-clip` (`actions/24/kdenlive-add-clip.svg`); aliases: kdenlive-add-clip-symbolic
- [x] `actions/kdenlive-add-color-clip` (`actions/24/kdenlive-add-color-clip.svg`); aliases: kdenlive-add-color-clip-symbolic
- [x] `actions/kdenlive-custom-effect` (`actions/24/kdenlive-custom-effect.svg`); aliases: edit_animation, edit_animation-symbolic, kdenlive-custom-effect-symbolic
- [x] `actions/kdenlive-insert-rect` (`actions/24/kdenlive-insert-rect.svg`); aliases: kdenlive-insert-rect-symbolic
- [x] `actions/kdenlive-insert-unicode` (`actions/24/kdenlive-insert-unicode.svg`); aliases: kdenlive-insert-unicode-symbolic
- [x] `actions/kdenlive-ripple` (`actions/24/kdenlive-ripple.svg`); aliases: kdenlive-ripple-symbolic
- [x] `actions/kdenlive-rolling` (`actions/24/kdenlive-rolling.svg`); aliases: kdenlive-rolling-symbolic
- [x] `actions/kdenlive-select-texts` (`actions/24/kdenlive-select-texts.svg`); aliases: kdenlive-select-texts-symbolic, step_object_Meter, step_object_Meter-symbolic
- [x] `actions/kdenlive-show-markers` (`actions/24/kdenlive-show-markers.svg`); aliases: kdenlive-show-markers-symbolic
- [x] `actions/kdenlive-slide` (`actions/24/kdenlive-slide.svg`); aliases: kdenlive-slide-symbolic
- [x] `actions/kdenlive-slip` (`actions/24/kdenlive-slip.svg`); aliases: kdenlive-slip-symbolic
- [x] `actions/kdenlive-split-audio` (`actions/24/kdenlive-split-audio.svg`); aliases: kdenlive-split-audio-symbolic
- [x] `actions/kdenlive-track_has_effect` (`actions/24/kdenlive-track_has_effect.svg`); aliases: exit_animations, exit_animations-symbolic, kdenlive-track_has_effect-symbolic
- [x] `actions/keyframe` (`actions/24/keyframe.svg`); aliases: keyframe-symbolic
- [x] `actions/keyframe-add` (`actions/24/keyframe-add.svg`); aliases: keyframe-add-symbolic
- [x] `actions/keyframe-disable` (`actions/24/keyframe-disable.svg`); aliases: keyframe-disable-symbolic
- [x] `actions/keyframe-duplicate` (`actions/24/keyframe-duplicate.svg`); aliases: keyframe-duplicate-symbolic
- [x] `actions/keyframe-next` (`actions/24/keyframe-next.svg`); aliases: keyframe-next-symbolic
- [x] `actions/keyframe-previous` (`actions/24/keyframe-previous.svg`); aliases: keyframe-previous-symbolic
- [x] `actions/keyframe-record` (`actions/24/keyframe-record.svg`); aliases: keyframe-record-symbolic
- [x] `actions/keyframe-remove` (`actions/24/keyframe-remove.svg`); aliases: keyframe-remove-symbolic
- [x] `actions/keyframe-warn` (`actions/24/keyframe-warn.svg`)
- [x] `actions/timeline-extract` (`actions/24/timeline-extract.svg`); aliases: timeline-extract-symbolic
- [x] `actions/timeline-insert` (`actions/24/timeline-insert.svg`); aliases: timeline-insert-symbolic
- [x] `actions/timeline-lift` (`actions/24/timeline-lift.svg`); aliases: timeline-lift-symbolic
- [x] `actions/timeline-mode-insert` (`actions/24/timeline-mode-insert.svg`); aliases: timeline-mode-insert-symbolic
- [x] `actions/timeline-mode-normal` (`actions/24/timeline-mode-normal.svg`); aliases: timeline-mode-normal-symbolic
- [x] `actions/timeline-mode-overwrite` (`actions/24/timeline-mode-overwrite.svg`); aliases: timeline-mode-overwrite-symbolic
- [x] `actions/timeline-overwrite` (`actions/24/timeline-overwrite.svg`); aliases: timeline-overwrite-symbolic
- [x] `actions/timeline-use-zone-off` (`actions/24/timeline-use-zone-off.svg`); aliases: timeline-use-zone-off-symbolic
- [x] `actions/timeline-use-zone-on` (`actions/24/timeline-use-zone-on.svg`); aliases: timeline-use-zone-on-symbolic

## D36: KStars, maps, Step and Krusader

- [x] `actions/city` (`actions/24/city.svg`); aliases: city-symbolic
- [x] `actions/coordinate` (`actions/24/coordinate.svg`); aliases: coordinate-symbolic
- [x] `actions/country` (`actions/24/country.svg`); aliases: country-symbolic
- [x] `actions/country-state` (`actions/24/country-state.svg`); aliases: country-state-symbolic
- [x] `actions/earthquake` (`actions/24/earthquake.svg`); aliases: earthquake-symbolic
- [x] `actions/find-location` (`actions/24/find-location.svg`); aliases: find-location-symbolic
- [x] `actions/kr_combine` (`actions/24/kr_combine.svg`); aliases: kr_combine-symbolic
- [x] `actions/kr_comparedirs` (`actions/24/kr_comparedirs.svg`); aliases: document-equal, document-equal-symbolic, kr_comparedirs-symbolic
- [x] `actions/kr_diskusage` (`actions/24/kr_diskusage.svg`); aliases: kr_diskusage-symbolic
- [x] `actions/kr_mountman` (`actions/24/kr_mountman.svg`); aliases: kr_mountman-symbolic
- [x] `actions/kr_syncbrowse_off` (`actions/24/kr_syncbrowse_off.svg`); aliases: kr_syncbrowse_off-symbolic
- [x] `actions/kr_syncbrowse_on` (`actions/24/kr_syncbrowse_on.svg`); aliases: kr_syncbrowse_on-symbolic
- [x] `actions/kr_unselect` (`actions/24/kr_unselect.svg`); aliases: hidemouse, hidemouse-symbolic, kmousetool_off, kmousetool_off-symbolic, kr_unselect-symbolic
- [x] `actions/kruler-east` (`actions/16/kruler-east.svg`); aliases: kruler-east-symbolic
- [x] `actions/kruler-south` (`actions/16/kruler-south.svg`); aliases: kruler-south-symbolic
- [x] `actions/kruler-west` (`actions/16/kruler-west.svg`); aliases: kruler-west-symbolic
- [x] `actions/kstars_cbound` (`actions/24/kstars_cbound.svg`); aliases: kstars_cbound-symbolic
- [x] `actions/kstars_clines` (`actions/24/kstars_clines.svg`); aliases: kstars_clines-symbolic
- [x] `actions/kstars_cnames` (`actions/24/kstars_cnames.svg`); aliases: kstars_cnames-symbolic
- [x] `actions/kstars_constellationart` (`actions/24/kstars_constellationart.svg`); aliases: kstars_constellationart-symbolic
- [x] `actions/kstars_deepsky` (`actions/24/kstars_deepsky.svg`); aliases: kstars_deepsky-symbolic
- [x] `actions/kstars_ekos` (`actions/24/kstars_ekos.svg`); aliases: kstars_ekos-symbolic
- [x] `actions/kstars_fitsviewer` (`actions/24/kstars_fitsviewer.svg`); aliases: kstars_fitsviewer-symbolic
- [x] `actions/kstars_grid` (`actions/24/kstars_grid.svg`); aliases: kstars_grid-symbolic
- [x] `actions/kstars_hgrid` (`actions/24/kstars_hgrid.svg`); aliases: kstars_hgrid-symbolic
- [x] `actions/kstars_horizon` (`actions/24/kstars_horizon.svg`); aliases: kstars_horizon-symbolic
- [x] `actions/kstars_indi` (`actions/24/kstars_indi.svg`); aliases: kstars_indi-symbolic
- [x] `actions/kstars_mw` (`actions/24/kstars_mw.svg`); aliases: kstars_mw-symbolic
- [x] `actions/kstars_satellites` (`actions/24/kstars_satellites.svg`); aliases: kstars_satellites-symbolic
- [x] `actions/kstars_solarsystem` (`actions/24/kstars_solarsystem.svg`); aliases: kstars_planets, kstars_planets-symbolic, kstars_solarsystem-symbolic
- [x] `actions/kstars_stars` (`actions/24/kstars_stars.svg`); aliases: kstars_stars-symbolic
- [x] `actions/kstars_supernovae` (`actions/24/kstars_supernovae.svg`); aliases: kstars_supernovae-symbolic
- [x] `actions/kt-add-feeds` (`actions/24/kt-add-feeds.svg`); aliases: kt-add-feeds-symbolic
- [x] `actions/kt-remove-feeds` (`actions/24/kt-remove-feeds.svg`); aliases: kt-remove-feeds-symbolic
- [x] `actions/kt-remove-filters` (`actions/24/kt-remove-filters.svg`); aliases: kt-remove-filters-symbolic
- [x] `actions/kt-start-all` (`actions/24/kt-start-all.svg`); aliases: kt-start-all-symbolic
- [x] `actions/map-flat` (`actions/24/map-flat.svg`); aliases: map-flat-symbolic
- [x] `actions/map-globe` (`actions/24/map-globe.svg`); aliases: map-globe-symbolic
- [x] `actions/map-gnomonic` (`actions/24/map-gnomonic.svg`); aliases: map-gnomonic-symbolic
- [x] `actions/map-mercator` (`actions/24/map-mercator.svg`); aliases: map-mercator-symbolic
- [x] `actions/step_object_ChargedParticle` (`actions/24/step_object_ChargedParticle.svg`); aliases: step_object_ChargedParticle-symbolic
- [x] `actions/step_object_CircularMotor` (`actions/24/step_object_CircularMotor.svg`); aliases: step_object_CircularMotor-symbolic
- [x] `actions/step_object_CoulombForce` (`actions/24/step_object_CoulombForce.svg`); aliases: step_object_CoulombForce-symbolic
- [x] `actions/step_object_GravitationForce` (`actions/24/step_object_GravitationForce.svg`); aliases: step_object_GravitationForce-symbolic
- [x] `actions/step_object_LinearMotor` (`actions/24/step_object_LinearMotor.svg`); aliases: step_object_LinearMotor-symbolic
- [x] `actions/step_object_SoftBody` (`actions/24/step_object_SoftBody.svg`); aliases: step_object_SoftBody-symbolic
- [x] `actions/step_object_Spring` (`actions/24/step_object_Spring.svg`); aliases: step_object_Spring-symbolic
- [x] `actions/step_object_WeightForce` (`actions/24/step_object_WeightForce.svg`); aliases: step_object_WeightForce-symbolic

## D37: Other actions (1 of 2)

- [x] `actions/PrePostCondition` (`actions/24/PrePostCondition.svg`); aliases: PrePostCondition-symbolic
- [x] `actions/accept_signal` (`actions/24/accept_signal.svg`); aliases: accept_signal-symbolic
- [x] `actions/automated-tasks` (`actions/16/automated-tasks.svg`); aliases: automated-tasks-symbolic
- [x] `actions/backgroundtool` (`actions/24/backgroundtool.svg`); aliases: backgroundtool-symbolic
- [x] `actions/builder-view-left-pane-symbolic` (`actions/16/builder-view-left-pane-symbolic.svg`)
- [x] `actions/crosshairs` (`actions/24/crosshairs.svg`); aliases: crosshairs-symbolic
- [x] `actions/cursor-cross` (`actions/32/cursor-cross.svg`); aliases: cursor-cross-symbolic
- [x] `actions/dependency` (`actions/24/dependency.svg`); aliases: dependency-symbolic
- [x] `actions/description` (`actions/24/description.svg`); aliases: description-symbolic
- [x] `actions/dfrac` (`actions/24/dfrac.svg`); aliases: dfrac-symbolic, smallfrac, smallfrac-symbolic
- [x] `actions/discrete` (`actions/24/discrete.svg`); aliases: discrete-symbolic
- [x] `actions/dontknow` (`actions/24/dontknow.svg`); aliases: dontknow-symbolic
- [x] `actions/entity` (`actions/24/entity.svg`); aliases: entity-symbolic
- [x] `actions/entrance_animations` (`actions/24/entrance_animations.svg`); aliases: entrance_animations-symbolic
- [x] `actions/errornext` (`actions/24/errornext.svg`); aliases: errornext-symbolic
- [x] `actions/errorprev` (`actions/24/errorprev.svg`); aliases: errorprev-symbolic
- [x] `actions/exception` (`actions/24/exception.svg`); aliases: exception-symbolic
- [x] `actions/final_activity` (`actions/24/final_activity.svg`); aliases: final_activity-symbolic
- [x] `actions/food` (`actions/24/food.svg`); aliases: food-symbolic
- [x] `actions/formula` (`actions/24/formula.svg`); aliases: formula-symbolic, x-shape-formula, x-shape-formula-symbolic
- [x] `actions/gtk-index` (`actions/24/gtk-index.svg`); aliases: gtk-index-symbolic, insert-tableofcontents, insert-tableofcontents-symbolic, view-table-of-contents-ltr, view-table-of-contents-ltr-symbolic
- [x] `actions/item` (`actions/24/item.svg`); aliases: item-symbolic
- [x] `actions/junction` (`actions/24/junction.svg`); aliases: junction-symbolic
- [x] `actions/know` (`actions/24/know.svg`); aliases: know-symbolic
- [x] `actions/license` (`actions/24/license.svg`); aliases: license-symbolic
- [x] `actions/markasblank` (`actions/24/markasblank.svg`); aliases: markasblank-symbolic
- [x] `actions/menu_new_sep` (`actions/24/menu_new_sep.svg`); aliases: gnumeric-object-line, gnumeric-object-line-symbolic, menu_new_sep-symbolic
- [x] `actions/messagebox_warning` (`actions/24/messagebox_warning.svg`); aliases: messagebox_warning-symbolic
- [x] `actions/mode1` (`actions/24/mode1.svg`); aliases: mode1-symbolic
- [x] `actions/mode2` (`actions/24/mode2.svg`); aliases: mode2-symbolic
- [x] `actions/mode3` (`actions/24/mode3.svg`); aliases: mode3-symbolic

## D38: Other actions (2 of 2)

- [x] `actions/mode4` (`actions/24/mode4.svg`); aliases: mode4-symbolic
- [x] `actions/mode5` (`actions/24/mode5.svg`); aliases: mode5-symbolic
- [x] `actions/motion_path_animations` (`actions/24/motion_path_animations.svg`); aliases: motion_path_animations-symbolic
- [x] `actions/multiple` (`actions/32/multiple.svg`); aliases: multiple-symbolic
- [x] `actions/nextfuzzy` (`actions/24/nextfuzzy.svg`); aliases: nextfuzzy-symbolic
- [x] `actions/nextfuzzyuntrans` (`actions/24/nextfuzzyuntrans.svg`); aliases: nextfuzzyuntrans-symbolic
- [x] `actions/nextuntranslated` (`actions/24/nextuntranslated.svg`); aliases: nextuntranslated-symbolic
- [x] `actions/nroot` (`actions/24/nroot.svg`); aliases: nroot-symbolic
- [x] `actions/paper-color` (`actions/24/paper-color.svg`); aliases: paper-color-symbolic
- [x] `actions/precondition` (`actions/24/precondition.svg`); aliases: precondition-symbolic
- [x] `actions/preflight-verifier` (`actions/24/preflight-verifier.svg`); aliases: preflight-verifier-symbolic
- [x] `actions/prevfuzzy` (`actions/24/prevfuzzy.svg`); aliases: prevfuzzy-symbolic
- [x] `actions/prevfuzzyuntrans` (`actions/24/prevfuzzyuntrans.svg`); aliases: prevfuzzyuntrans-symbolic
- [x] `actions/prevuntranslated` (`actions/24/prevuntranslated.svg`); aliases: prevuntranslated-symbolic
- [x] `actions/question` (`actions/24/question.svg`); aliases: question-symbolic; **same-named SVG exists:** `icons-svg/actions/symbols/question.svg`
- [x] `actions/realization` (`actions/24/realization.svg`); aliases: realization-symbolic
- [x] `actions/reverse` (`actions/24/reverse.svg`); aliases: reverse-symbolic
- [x] `actions/roll` (`actions/24/roll.svg`); aliases: roll-symbolic
- [x] `actions/send_signal` (`actions/24/send_signal.svg`); aliases: send_signal-symbolic
- [x] `actions/sqrt` (`actions/24/sqrt.svg`); aliases: sqrt-symbolic
- [x] `actions/stickers` (`actions/24/stickers.svg`); aliases: stickers-symbolic
- [x] `actions/story-editor` (`actions/24/story-editor.svg`); aliases: story-editor-symbolic
- [x] `actions/texlion` (`actions/24/texlion.svg`); aliases: animal, animal-symbolic, dvisearch, dvisearch-symbolic, latex, latex-symbolic, texlion-symbolic, viewdvi, viewdvi-symbolic
- [x] `actions/umbrello_diagram_deployment` (`actions/24/umbrello_diagram_deployment.svg`); aliases: umbrello_diagram_deployment-symbolic
- [x] `actions/uniassociation` (`actions/24/uniassociation.svg`); aliases: math3, math3-symbolic, uniassociation-symbolic
- [x] `actions/unmarkasblank` (`actions/24/unmarkasblank.svg`); aliases: unmarkasblank-symbolic
- [x] `actions/value-decrease` (`actions/24/value-decrease.svg`); aliases: spinbox-decrease, value-decrease-symbolic, zoom-out-map, zoom-out-map-symbolic
- [x] `actions/view-unsplit-effect` (`actions/24/view-unsplit-effect.svg`); aliases: view-unsplit-effect-symbolic
- [x] `actions/warnnext` (`actions/24/warnnext.svg`); aliases: warnnext-symbolic
- [x] `actions/warnprev` (`actions/24/warnprev.svg`); aliases: warnprev-symbolic

## D39: Emotes

- [x] `emotes/drink-beer` (`emotes/22/drink-beer.svg`)
- [x] `emotes/drink-martini` (`emotes/22/drink-martini.svg`)
- [x] `emotes/face-angel` (`emotes/22/face-angel.svg`)
- [x] `emotes/face-angry` (`emotes/22/face-angry.svg`)
- [x] `emotes/face-clown` (`emotes/22/face-clown.svg`)
- [x] `emotes/face-confused` (`emotes/22/face-confused.svg`)
- [x] `emotes/face-cool` (`emotes/22/face-cool.svg`)
- [x] `emotes/face-crying` (`emotes/22/face-crying.svg`)
- [x] `emotes/face-devilish` (`emotes/22/face-devilish.svg`)
- [x] `emotes/face-embarrassed` (`emotes/22/face-embarrassed.svg`)
- [x] `emotes/face-glasses` (`emotes/22/face-glasses.svg`)
- [x] `emotes/face-hug-left` (`emotes/22/face-hug-left.svg`)
- [x] `emotes/face-hug-right` (`emotes/22/face-hug-right.svg`)
- [x] `emotes/face-in-love` (`emotes/22/face-in-love.svg`)
- [x] `emotes/face-kiss` (`emotes/22/face-kiss.svg`)
- [x] `emotes/face-laughing` (`emotes/22/face-laughing.svg`)
- [x] `emotes/face-ninja` (`emotes/22/face-ninja.svg`)
- [x] `emotes/face-pirate` (`emotes/22/face-pirate.svg`)
- [x] `emotes/face-plain` (`emotes/22/face-plain.svg`)
- [x] `emotes/face-quiet` (`emotes/22/face-quiet.svg`)
- [x] `emotes/face-raspberry` (`emotes/22/face-raspberry.svg`)
- [x] `emotes/face-sad` (`emotes/22/face-sad.svg`)
- [x] `emotes/face-sick` (`emotes/22/face-sick.svg`)
- [x] `emotes/face-sleeping` (`emotes/22/face-sleeping.svg`)
- [x] `emotes/face-smile-big` (`emotes/22/face-smile-big.svg`)
- [x] `emotes/face-smile-grin` (`emotes/22/face-smile-grin.svg`)
- [x] `emotes/face-smirk` (`emotes/22/face-smirk.svg`)
- [x] `emotes/face-surprise` (`emotes/22/face-surprise.svg`)
- [x] `emotes/face-uncertain` (`emotes/22/face-uncertain.svg`)
- [x] `emotes/face-wink` (`emotes/22/face-wink.svg`)
- [x] `emotes/face-worried` (`emotes/22/face-worried.svg`)
- [x] `emotes/face-yawn` (`emotes/22/face-yawn.svg`)
- [x] `emotes/food-cake` (`emotes/22/food-cake.svg`)

## A01: Aliases

- [x] `actions/activities` <- activities-symbolic, diag_activity-symbolic, umbrello_diagram_activity-symbolic
- [x] `actions/add-placemark` <- add-placemark-symbolic, edit-paste-in-place, edit-paste-in-place-symbolic, gps, gps-symbolic, map-symbolic, mark-location, mark-location-symbolic
- [x] `actions/add-subtitle` <- add-subtitle-symbolic
- [x] `actions/address-book-new` <- address-book-new-symbolic, addressbook-details-symbolic, adress-book-new, adress-book-new-symbolic, bibtex-symbolic, component-symbolic, contents-symbolic, diag_component, diag_component-symbolic, documentation-symbolic, file-catalog-symbolic, identity, identity-symbolic, tag-addressbook-symbolic, umbrello_diagram_component, umbrello_diagram_component-symbolic, view-pim-contacts-symbolic, view-tasks-unscheduled-symbolic, viewbib-symbolic, places/folder-book, places/folder-book-symbolic **[choose]** or `actions/contents`, `actions/document-multiple`, `actions/plugins`, `apps/office-address-book`
- [x] `actions/adjustcurves` <- adjustcurves-symbolic
- [x] `actions/adjusthsl` <- adjusthsl-symbolic
- [x] `actions/adjustlevels` <- adjustlevels-symbolic
- [x] `actions/adjustrgb` <- adjustrgb-symbolic
- [x] `actions/aggregation` <- aggregation-symbolic
- [x] `actions/align-horizontal-baseline` <- align-horizontal-baseline-symbolic
- [x] `actions/align-horizontal-bottom-out` <- align-horizontal-bottom-out-symbolic
- [x] `actions/align-horizontal-center` <- align-horizontal-center-symbolic, object-align-horizontal-center-calligra-symbolic
- [x] `actions/align-horizontal-left` <- align-horizontal-left-symbolic, dialog-align-and-distribute, dialog-align-and-distribute-symbolic, object-align-horizontal-left-calligra-symbolic
- [x] `actions/align-horizontal-left-out` <- align-horizontal-left-out-symbolic
- [x] `actions/align-horizontal-left-to-anchor` <- align-horizontal-left-to-anchor-symbolic
- [x] `actions/align-horizontal-node` <- align-horizontal-node-symbolic
- [x] `actions/align-horizontal-right` <- align-horizontal-right-symbolic, object-align-horizontal-right-calligra-symbolic
- [x] `actions/align-horizontal-right-out` <- align-horizontal-right-out-symbolic
- [x] `actions/align-horizontal-right-to-anchor` <- align-horizontal-right-to-anchor-symbolic
- [x] `actions/align-horizontal-top-out` <- align-horizontal-top-out-symbolic
- [x] `actions/align-vertical-baseline` <- align-vertical-baseline-symbolic
- [x] `actions/align-vertical-bottom` <- align-vertical-bottom-symbolic, object-align-vertical-bottom-calligra, object-align-vertical-bottom-calligra-symbolic
- [x] `actions/align-vertical-bottom-out` <- align-vertical-bottom-out-symbolic, align-vertical-bottom-to-anchor-symbolic, object-align-vertical-bottom-top-calligra, object-align-vertical-bottom-top-calligra-symbolic
- [x] `actions/align-vertical-center` <- align-vertical-center-symbolic, object-align-vertical-center-calligra, object-align-vertical-center-calligra-symbolic
- [x] `actions/align-vertical-node` <- align-vertical-node-symbolic
- [x] `actions/align-vertical-top` <- align-vertical-top-symbolic, object-align-vertical-top-calligra, object-align-vertical-top-calligra-symbolic
- [x] `actions/align-vertical-top-out` <- align-vertical-top-out-symbolic
- [x] `actions/align-vertical-top-to-anchor` <- align-vertical-top-to-anchor-symbolic
- [x] `actions/amarok_cart_add` <- amarok_cart_add-symbolic
- [x] `actions/amarok_cart_remove` <- amarok_cart_remove-symbolic
- [x] `actions/amarok_cart_view` <- amarok_cart_view-symbolic, view-media-publisher-symbolic
- [x] `actions/amarok_change_language` <- amarok_change_language-symbolic, languages-symbolic, qa-symbolic **[choose]** or `actions/language-chooser`, `preferences/preferences-desktop-locale`
- [x] `actions/anchor` <- anchor-symbolic, port, port-symbolic, step_object_Anchor, step_object_Anchor-symbolic, step_object_Pin, step_object_Pin-symbolic
- [x] `actions/animation-stage` <- animation-stage-symbolic, kdenlive-add-slide-clip, kdenlive-add-slide-clip-symbolic, tool-animator-symbolic **[choose]** or `actions/tool-animator`
- [x] `actions/application-exit` <- application-exit-symbolic, gtk-quit-symbolic
- [x] `actions/application-menu` <- application-menu-symbolic, menu_new-symbolic, open-menu-symbolic, preferences-other, preferences-other-symbolic, apps/preferences-other-symbolic **[choose]** or `preferences/preferences-other`
- [x] `actions/appointment-new` <- accept_time_event-symbolic, amarok_clock-symbolic, appointment-new-symbolic, change-date-symbolic, clock-large-symbolic, clock-symbolic, edit-undo-history, edit-undo-history-symbolic, gnumeric-pagesetup-hf-time-symbolic, knotes_alarm-symbolic, kt-bandwidth-scheduler-symbolic, shallow-history-symbolic, smallclock-symbolic, view-history-symbolic **[choose]** or `actions/clock`, `actions/deep-history`
- [x] `actions/approved` <- approved-symbolic, games-achievements, games-achievements-symbolic
- [x] `actions/archive-extract` <- archive-extract-symbolic, ktnef_extract_all_to-symbolic, ktnef_extract_to-symbolic
- [x] `actions/archive-insert` <- archive-insert-symbolic
- [x] `actions/archive-remove` <- archive-remove-symbolic
- [x] `actions/artifact` <- artifact-symbolic, view-continuous-symbolic
- [x] `actions/association` <- association-symbolic
- [x] `actions/atmosphere` <- atmosphere-symbolic
- [x] `actions/auto-transition` <- auto-transition-symbolic
- [x] `actions/auto-type` <- auto-type-symbolic
- [x] `actions/autocorrection` <- autocorrection-symbolic
- [x] `actions/backup` <- backup-symbolic **[choose]** or `places/user-trash`
- [x] `actions/bboxnext` <- bboxnext-symbolic
- [x] `actions/bboxprev` <- bboxprev-symbolic
- [x] `actions/black_sum` <- black_sum-symbolic
- [x] `actions/blurfx` <- blurfx-symbolic
- [x] `actions/blurimage` <- blurimage-symbolic
- [x] `actions/bookmark-edit` <- bookmark-edit-symbolic
- [x] `actions/bookmark-new` <- bookmark-add-folder-symbolic, bookmark-add-symbolic, bookmark-new-list-symbolic, bookmark-new-symbolic, places/folder-bookmark, places/folder-bookmark-symbolic **[choose]** or `actions/bookmark-add-folder`, `actions/bookmark-new-list`
- [x] `actions/bookmark-remove` <- bookmark-remove-symbolic
- [x] `actions/bookmarks` <- bookmark-toolbar-symbolic, bookmarks-organize-symbolic, bookmarks-symbolic, file-library-symbolic
- [x] `actions/borderpainter` <- borderpainter-symbolic, format-border-style, format-border-style-symbolic
- [x] `actions/bordertool` <- bordertool-symbolic, format-stroke-color, format-stroke-color-symbolic

## A02: Aliases

- [x] `actions/bqm-remove` <- bqm-remove-symbolic, edit-delete-remove, edit-delete-remove-symbolic, im-ban-user-symbolic, kt-remove-symbolic, list-remove-all-symbolic, list-remove-symbolic, media-track-remove-amarok-symbolic, paint-none, paint-none-symbolic, project_remove-symbolic, remove-symbolic
- [x] `actions/brightness-high` <- brightness-high-symbolic, high-brightness, high-brightness-symbolic
- [x] `actions/brightness-low` <- brightness-low-symbolic, low-brightness, low-brightness-symbolic
- [x] `actions/bwtonal` <- bwtonal-symbolic
- [x] `actions/call-start` <- call-start-symbolic
- [x] `actions/call-stop` <- call-end-symbolic, call-stop-symbolic
- [x] `actions/call-voicemail` <- call-voicemail-symbolic
- [x] `actions/category` <- category-symbolic
- [x] `actions/category2parent` <- category2parent-symbolic
- [x] `actions/cell_edit` <- cell_edit-symbolic, checkbox-checked-symbolic, document-edit-symbolic, document-sign-symbolic, edit-entry-symbolic, edit-map-symbolic, edit-rename-symbolic, edit-symbolic, editimage-symbolic, editor-symbolic, edittext-symbolic, entry-edit-symbolic, gnumeric-comment-edit-symbolic, gnumeric-link-edit-symbolic, group-edit-symbolic, gtk-edit-symbolic, layer-rename, layer-rename-symbolic, media-track-edit-amarok-symbolic, open-for-editing-symbolic **[choose]** or `actions/document-edit`, `actions/edit-rename`
- [x] `actions/channelmixer` <- channelmixer-symbolic
- [x] `actions/character-set` <- character-set-symbolic
- [x] `actions/charcoaltool` <- charcoaltool-symbolic
- [x] `actions/check_constraint` <- check_constraint-symbolic
- [x] `actions/child2category` <- child2category-symbolic
- [x] `actions/choice-rhomb` <- branch-symbolic, choice-rhomb-symbolic **[choose]** or `actions/branch`
- [x] `actions/choice-round` <- choice-round-symbolic
- [x] `actions/chronometer` <- chronometer-lap-symbolic, chronometer-symbolic **[choose]** or `actions/chronometer-lap`
- [x] `actions/chronometer-pause` <- chronometer-pause-symbolic
- [x] `actions/chronometer-start` <- chronometer-start-symbolic, player-time, player-time-symbolic
- [x] `actions/circular-arrow-shape` <- circular-arrow-shape-symbolic (target has only 9 sizes, see P)
- [x] `actions/code-block` <- beamerblock-symbolic, class-or-package-symbolic, code-block-symbolic, package-symbolic
- [x] `actions/code-class` <- class-symbolic, code-class-symbolic, diag_class-symbolic, umbrello_diagram_class-symbolic
- [x] `actions/code-context` <- code-context-symbolic, verb-symbolic, verbatim-symbolic
- [x] `actions/code-function` <- code-function-symbolic
- [x] `actions/code-typedef` <- code-typedef-symbolic, datatype, datatype-symbolic
- [x] `actions/code-variable` <- code-variable-symbolic, enum, enum-symbolic
- [x] `actions/collapse-all` <- collapse-all-symbolic, window-shade, window-shade-symbolic
- [x] `actions/color-gradient` <- color-gradient-symbolic, gradient-symbolic
- [x] `actions/color-management` <- color-management-symbolic, color-profile, color-profile-symbolic, colormanagement-symbolic
- [x] `actions/color-mode-black-white` <- color-mode-black-white-symbolic
- [x] `actions/color-mode-hue-shift-negative` <- color-mode-hue-shift-negative-symbolic
- [x] `actions/color-mode-hue-shift-positive` <- color-mode-hue-shift-positive-symbolic
- [x] `actions/color-mode-invert-image` <- color-mode-invert-image-symbolic
- [x] `actions/color-mode-invert-text` <- color-mode-invert-text-symbolic
- [x] `actions/color-picker` <- color-picker-symbolic, color-select-symbolic, gtk-color-picker, gtk-color-picker-symbolic, gtk-select-color, gtk-select-color-symbolic, kstars_colors, kstars_colors-symbolic, tool_color_picker, tool_color_picker-symbolic
- [x] `actions/color-picker-grey` <- color-picker-grey-symbolic
- [x] `actions/color-picker-white` <- color-picker-white-symbolic
- [x] `actions/colorfx` <- colorfx-symbolic
- [x] `actions/colorneg` <- colorneg-symbolic
- [x] `actions/colors-chromablue` <- colors-chromablue-symbolic
- [x] `actions/colors-chromagreen` <- colors-chromagreen-symbolic
- [x] `actions/colors-chromared` <- colors-chromared-symbolic
- [x] `actions/combined_fragment` <- combined_fragment-symbolic
- [x] `actions/compass` <- compass-symbolic
- [x] `actions/composite-track-off` <- composite-track-off-symbolic (target has only 4 sizes, see P)
- [x] `actions/composite-track-on` <- composite-track-on-symbolic (target has only 4 sizes, see P)
- [x] `actions/composite-track-preview` <- composite-track-preview-symbolic
- [x] `actions/composition` <- composition-symbolic
- [x] `actions/configure` <- albumfolder-properties-symbolic, configure-symbolic, configure-toolbars-symbolic, configure_kile-symbolic, configure_project-symbolic, games-config-custom-symbolic, games-config-options-symbolic, gtk-preferences-symbolic, preferences-system-symbolic, settings-configure-symbolic, step_object_Controller-symbolic
- [x] `actions/contrast` <- contrast-symbolic
- [x] `actions/copy-coordinates` <- copy-coordinates-symbolic (target has only 3 sizes, see P)
- [x] `actions/dashboard-show` <- dashboard-show-symbolic (target has only 3 sizes, see P)
- [x] `actions/database-change-key` <- database-change-key-symbolic (target has only 3 sizes, see P)
- [x] `actions/database-index` <- database-index-symbolic (target has only 3 sizes, see P)
- [x] `actions/dblatex` <- dblatex-symbolic, places/network-server-database, places/network-server-database-symbolic, places/repository, places/repository-symbolic, places/server-database, places/server-database-symbolic (target has only 3 sizes, see P)
- [x] `actions/deep-history` <- deep-history-symbolic (target has only 3 sizes, see P)
- [x] `actions/delete-comment` <- delete-comment-symbolic, gnumeric-comment-delete, gnumeric-comment-delete-symbolic (target has only 3 sizes, see P)
- [x] `actions/dialog-cancel` <- action-unavailable-symbolic, cards-block-symbolic, dialog-cancel-symbolic, edit-none-symbolic, end_of_life-symbolic, error-symbolic, filename-ignore-amarok-symbolic, gtk-cancel-symbolic, gtk-stop-symbolic, mail-thread-ignored-symbolic **[choose]** or `actions/gtk-stop`, `status/dialog-error`

## A03: Aliases

- [x] `actions/dialog-messages` <- callout-shape-symbolic, comment-symbolic, dialog-messages-symbolic, edit-comment-symbolic, filename-comment-amarok-symbolic, gnumeric-comment-add-symbolic, imagecomment-symbolic, kmouth-phrase-symbolic, message-new, message-new-symbolic, output_win-symbolic, pdf-annotations-symbolic, preferences-indicator-amarok-symbolic, tool_review-symbolic, view-conversation-balloon-symbolic, viewlog-symbolic **[choose]** or `actions/edit-comment`, `apps/utilities-log-viewer`
- [x] `actions/dialog-ok-apply` <- answer-correct-symbolic, answer-symbolic, checkbox-symbolic, checkmark, checkmark-symbolic, dialog-ok-apply-symbolic, dialog-ok-symbolic, games-endturn-symbolic, gtk-apply-symbolic, gtk-ok-symbolic, gtk-yes-symbolic, kt-check-data-symbolic, object-select-symbolic, emblems/emblem-default-symbolic, emblems/emblem-ok-symbolic
- [x] `actions/dialog-scripts` <- amarok_scripts-symbolic, dialog-scripts-symbolic, new-command-alarm-symbolic, scriptnew-symbolic, view-services-scripted-amarok-symbolic, apps/utilities-terminal-symbolic, places/folder-script, places/folder-script-symbolic **[choose]** or `actions/scriptnew`
- [x] `actions/document-close` <- document-close-symbolic (target has only 3 sizes, see P)
- [x] `actions/document-edit-sign` <- document-edit-sign-symbolic, filename-composer-amarok, filename-composer-amarok-symbolic (target has only 3 sizes, see P)
- [x] `actions/document-export` <- document-export-ocal-symbolic, document-export-symbolic, document-export-table-symbolic, export-symbolic (target has only 4 sizes, see P)
- [x] `actions/document-import` <- albumfolder-importimages, albumfolder-importimages-symbolic, document-import-ocal-symbolic, document-import-symbolic, media-import-audio-cd, media-import-audio-cd-symbolic (target has only 4 sizes, see P)
- [x] `actions/document-new` <- document-new-symbolic, document-single, document-single-symbolic
- [x] `actions/document-open` <- document-open-symbolic
- [x] `actions/document-open-folder` <- document-open-data-symbolic, document-open-folder-symbolic, scriptopen, scriptopen-symbolic, tag-folder, tag-folder-symbolic, apps/system-file-manager-symbolic
- [x] `actions/document-open-recent` <- document-open-recent-symbolic (target has only 3 sizes, see P)
- [x] `actions/document-open-remote` <- document-open-remote-symbolic (target has only 3 sizes, see P)
- [x] `actions/document-preview-archive` <- dialog-icon-preview, dialog-icon-preview-symbolic, document-edit-verify-symbolic, document-preview-archive-symbolic, document-preview-symbolic, document-print-preview-symbolic, preview-symbolic, project_show-symbolic, wizard_pdftools-symbolic
- [x] `actions/document-print` <- document-print-frame-symbolic, document-print-symbolic, dvips-symbolic, pdftex-symbolic, viewps-symbolic, wizard_pstools-symbolic, places/folder-print, places/folder-print-symbolic **[choose]** or `devices/printer`
- [x] `actions/document-print-direct` <- document-print-direct-symbolic (target has only 3 sizes, see P)
- [x] `actions/document-properties` <- dialog-object-properties, dialog-object-properties-symbolic, document-properties-symbolic, gtk-properties-symbolic, kstars_advanced, kstars_advanced-symbolic, practice-setup, practice-setup-symbolic, tag-properties, tag-properties-symbolic
- [x] `actions/document-save` <- document-save-symbolic, gtk-floppy, gtk-floppy-symbolic, modified, modified-symbolic, system-save-session, system-save-session-symbolic **[choose]** or `devices/media-floppy`
- [x] `actions/document-save-all` <- document-save-all-symbolic, geany-save-all, geany-save-all-symbolic (target has only 3 sizes, see P)
- [x] `actions/document-save-as` <- document-save-as-symbolic (target has only 3 sizes, see P)
- [x] `actions/document-send` <- document-send-symbolic (target has only 3 sizes, see P)
- [x] `actions/document-share` <- document-share-symbolic, send-to-symbolic, umbrello_diagram_collaboration, umbrello_diagram_collaboration-symbolic, emblems/emblem-shared-symbolic (target has only 3 sizes, see P)
- [x] `actions/download-later` <- download-later-symbolic, mail-download-later, mail-download-later-symbolic (target has only 3 sizes, see P)
- [x] `actions/draw-calligraphic` <- calligraphy-symbolic, draw-calligraphic-symbolic
- [x] `actions/draw-freehand` <- draw-freehand-symbolic, tool_pen, tool_pen-symbolic
- [x] `actions/draw-path` <- createpath-symbolic, draw-path-symbolic, mpost, mpost-symbolic, path-mode-bezier, path-mode-bezier-symbolic
- [x] `actions/draw-rectangle` <- box-symbolic, draw-rectangle-symbolic, object-stroke, object-stroke-symbolic, object_node, object_node-symbolic, rectangle-shape-symbolic, step_object_Box-symbolic, tool_rectangle-symbolic **[choose]** or `actions/box`
- [x] `actions/edit-clear` <- document-cleanup, document-cleanup-symbolic, edit-clear-list-symbolic, edit-clear-locationbar-rtl-symbolic, edit-clear-rtl-symbolic, edit-clear-symbolic, edit-clear-symbolic-rtl, gtk-clear-symbolic (target has only 3 sizes, see P)
- [x] `actions/edit-clear-history` <- edit-clear-all-symbolic, edit-clear-history-symbolic **[choose]** or `actions/edit-clear-all` (target has only 3 sizes, see P)
- [x] `actions/edit-cut` <- edit-cut-symbolic (target has only 4 sizes, see P)
- [x] `actions/edit-delete` <- albumfolder-user-trash-symbolic, bqm-rmqueue-symbolic, delete-symbolic, draw-eraser-delete-objects, draw-eraser-delete-objects-symbolic, edit-delete-symbolic, entry-delete-symbolic, group-delete-symbolic, knotes_delete-symbolic, mail-deleted-symbolic, remove-amarok, remove-amarok-symbolic, usermenu-delete, usermenu-delete-symbolic

## A04: Aliases

- [x] `actions/edit-download` <- cloud-download-symbolic, download-amarok, download-amarok-symbolic, download-symbolic, edit-download-symbolic, get-hot-new-stuff-symbolic, kt-set-max-download-speed-symbolic, mail-download-now, mail-download-now-symbolic **[choose]** or `actions/download`
- [x] `actions/edit-find` <- edit-find-mail-symbolic, edit-find-project, edit-find-project-symbolic, edit-find-symbolic, edit-find-user-symbolic, file-search-symbolic, filegrep, filegrep-symbolic, preferences-system-search-symbolic, projectgrep, projectgrep-symbolic, search-symbolic, system-search-symbolic, transsearch-symbolic, places/folder-saved-search-symbolic **[choose]** or `actions/edit-find-mail`, `actions/edit-find-user`
- [x] `actions/edit-find-replace` <- edit-find-replace-symbolic
- [x] `actions/edit-move` <- edit-move-symbolic (target has only 3 sizes, see P)
- [x] `actions/edit-paste` <- edit-paste-symbolic
- [x] `actions/edit-redo` <- edit-redo-symbolic, edit-undo-rtl-symbolic, edit-undo-symbolic-rtl, gtk-undelete-rtl, gtk-undelete-rtl-symbolic
- [x] `actions/edit-reset` <- edit-reset-symbolic
- [x] `actions/edit-select` <- arrow-symbolic, cursor-arrow-symbolic, edit-select-symbolic, followmouse-symbolic, kmousetool_on-symbolic, labplot-cursor-arrow-symbolic, pointer-symbolic, preview_sel-symbolic, select-symbolic, selection-symbolic, tool-pointer-symbolic
- [x] `actions/edit-select-all` <- edit-select-all-symbolic, region, region-symbolic (target has only 4 sizes, see P)
- [x] `actions/edit-select-invert` <- edit-select-invert-symbolic, image-invert-symbolic, invertimage, invertimage-symbolic, tag-reset, tag-reset-symbolic (target has only 4 sizes, see P)
- [x] `actions/edit-select-lasso` <- edit-select-lasso-symbolic, tool_free_form_selection-symbolic (target has only 3 sizes, see P)
- [x] `actions/edit-select-none` <- edit-select-none-symbolic (target has only 4 sizes, see P)
- [x] `actions/edit-select-text` <- edit-select-text-symbolic (target has only 3 sizes, see P)
- [x] `actions/edit-undo` <- edit-redo-rtl-symbolic, edit-redo-symbolic-rtl, edit-undo-symbolic, gtk-undelete-ltr, gtk-undelete-ltr-symbolic
- [x] `actions/fill-color` <- color-fill-symbolic, dialog-fill-and-stroke, dialog-fill-and-stroke-symbolic, fill-color-symbolic, format-fill-color-symbolic, tool_flood_fill-symbolic
- [x] `actions/folder-new` <- action-albumfolder-importdir2-symbolic, albumfolder-importdir, albumfolder-importdir-symbolic, albumfolder-new-symbolic, archive-insert-directory-symbolic, folder-new-symbolic, group-new-symbolic, project_archive, project_archive-symbolic **[choose]** or `actions/archive-insert-directory`
- [x] `actions/fork` <- activity-fork-symbolic, fork-symbolic
- [x] `actions/format-line-spacing-triple` <- bigskip-symbolic, format-line-spacing-triple-symbolic
- [x] `actions/format-text-bold` <- format-text-bold-symbolic, gtk-bold, gtk-bold-symbolic, strong, strong-symbolic (target has only 3 sizes, see P)
- [x] `actions/format-text-code` <- format-text-code-symbolic (target has only 3 sizes, see P)
- [x] `actions/format-text-italic` <- artistictext-tool-symbolic, emph, emph-symbolic, format-text-italic-symbolic, slanted-symbolic
- [x] `actions/format-text-underline` <- format-text-underline-symbolic (target has only 3 sizes, see P)
- [x] `actions/generalise` <- containment-symbolic, generalisation, generalisation-symbolic, generalise-symbolic
- [x] `actions/gnumeric-graphguru` <- gnumeric-graphguru-symbolic, office-chart-line-symbolic, step_object_Graph-symbolic, view-media-chart-symbolic **[choose]** or `actions/office-chart-line`
- [x] `actions/go-down` <- arrow-down-symbolic, bqm-update, bqm-update-symbolic, draw-arrow-down-symbolic, expand-symbolic, go-down-search-symbolic, go-down-symbolic, usermenu-down, usermenu-down-symbolic, window-minimize-symbolic **[choose]** or `actions/expand`, `actions/window-minimize`
- [x] `actions/go-down-skip` <- arrow-down-double-symbolic, go-down-skip-symbolic, window-keep-below, window-keep-below-symbolic
- [x] `actions/go-home` <- akonadi-phone-home-symbolic, go-home-large-symbolic, go-home-symbolic, lastfm-neighbour, lastfm-neighbour-symbolic, places/user-home, places/user-home-symbolic
- [x] `actions/go-next` <- arrow-right-symbolic, draw-arrow-forward-symbolic, go-next-symbolic, go-next-view-page-symbolic, go-next-view-symbolic, go-previous-rtl-symbolic, go-previous-symbolic-rtl
- [x] `actions/go-next-skip` <- arrow-right-double-symbolic, go-next-skip-symbolic
- [x] `actions/go-previous` <- arrow-left-symbolic, draw-arrow-back-symbolic, go-next-rtl-symbolic, go-next-symbolic-rtl, go-previous-symbolic, go-previous-view-page-symbolic, go-previous-view-symbolic
- [x] `actions/go-previous-skip` <- arrow-left-double-symbolic, go-previous-skip-symbolic
- [x] `actions/go-up` <- arrow-up-symbolic, bqm-commit, bqm-commit-symbolic, collapse-symbolic, draw-arrow-up-symbolic, go-up-search-symbolic, go-up-symbolic, usermenu-up, usermenu-up-symbolic, window-maximize-symbolic **[choose]** or `actions/collapse`, `actions/window-maximize`

## A05: Aliases

- [x] `actions/go-up-skip` <- arrow-up-double-symbolic, go-up-skip-symbolic, window-keep-above, window-keep-above-symbolic
- [x] `actions/gtk-no` <- dialog-close-symbolic, geany-close-all-symbolic, gtk-close-symbolic, gtk-no-symbolic, kontes_close-symbolic, tab-close-other-symbolic, window-close-symbolic **[choose]** or `actions/application-exit`
- [x] `actions/help-about` <- documentinfo-symbolic, exifinfo-symbolic, help-about-symbolic, help-contextual-symbolic, help-feedback-symbolic, help-hint-symbolic, help-latex-symbolic, info, info-symbolic, kdocumentinfo-symbolic, kt-info-widget-symbolic **[choose]** or `actions/help-contents`, `status/dialog-information`
- [x] `actions/help-contents` <- help-contents-symbolic
- [x] `actions/help-donate` <- donate, donate-symbolic, help-donate-symbolic, lastfm-recommended, lastfm-recommended-symbolic, like, like-symbolic, love, love-amarok, love-amarok-symbolic, love-symbolic, emblems/emblem-favorite-symbolic
- [x] `actions/help-whatsthis` <- help-whatsthis-symbolic (target has only 3 sizes, see P)
- [x] `actions/im-user` <- actor-symbolic, amarok_artist-symbolic, filename-artist-amarok-symbolic, gearhead-shape-symbolic, im-user-symbolic, lastfm-personal, lastfm-personal-symbolic, math9, math9-symbolic, presence_unknown-symbolic, social-symbolic, umbrello_diagram_usecase-symbolic, user-identity-symbolic, user-symbolic, view-media-artist-symbolic, view-process-own-symbolic, x-clementine-artist-symbolic, applets/user-identity, places/folder-image-people, places/folder-image-people-symbolic, places/user-identity, places/user-identity-symbolic
- [x] `actions/kdenlive-select-images` <- edit-image-symbolic, kdenlive-select-images-symbolic, tool_imageeffects-symbolic (target has only 3 sizes, see P)
- [x] `actions/kt-add-filters` <- kt-add-filters-symbolic
- [x] `actions/kt-chunks` <- kt-chunks-symbolic (target has only 3 sizes, see P)
- [x] `actions/kt-magnet` <- kt-magnet-symbolic
- [x] `actions/kt-queue-manager` <- kt-queue-manager-symbolic (target has only 3 sizes, see P)
- [x] `actions/kt-set-max-upload-speed` <- cloud-upload-symbolic, kt-set-max-upload-speed-symbolic
- [x] `actions/kt-stop-all` <- kt-stop-all-symbolic
- [x] `actions/labplot-xy-plot-two-axes` <- labplot-xy-plot-two-axes-symbolic (target has only 4 sizes, see P)
- [x] `actions/link` <- edit-link-symbolic, link-symbolic, tag-assigned-symbolic, mimetypes/application-x-ms-shortcut (target has only 3 sizes, see P)
- [x] `actions/list-add` <- bqm-add, bqm-add-symbolic, bqm-addqueue, bqm-addqueue-symbolic, contact-new-symbolic, gtk-add-symbolic, im-irc-symbolic, irc-join-channel-symbolic, lighttableadd-symbolic, list-add-symbolic, media-track-add-amarok-symbolic, project_add-symbolic, spinbox-increase, value-increase, value-increase-symbolic, zoom-in-map, zoom-in-map-symbolic
- [x] `actions/media-playback-pause` <- kt-pause-symbolic, media-playback-pause-symbolic
- [x] `actions/media-playback-start` <- kt-start-symbolic, media-playback-start-symbolic, practice-start-symbolic, preferences-media-playback-amarok-symbolic, umbrello_diagram_state-symbolic
- [x] `actions/media-playback-stop` <- kt-stop-symbolic, media-playback-stop-symbolic, practice-stop-symbolic
- [x] `actions/media-skip-backward` <- initial_state-symbolic, media-skip-backward-symbolic
- [x] `actions/media-skip-forward` <- end_state-symbolic, media-skip-forward-symbolic
- [x] `actions/network-connect` <- gtk-connect, gtk-connect-symbolic, network-connect-symbolic, offline-settings-symbolic, online-symbolic, relationship, relationship-symbolic
- [x] `actions/network-disconnect` <- gtk-disconnect, gtk-disconnect-symbolic, network-disconnect-symbolic, offline-symbolic
- [x] `actions/notification-inactive` <- notification-inactive-symbolic
- [x] `actions/notifications` <- notifications-symbolic
- [x] `actions/object-rotate-left` <- image-rotate-left-symbolic, object-rotate-left-symbolic (target has only 4 sizes, see P)
- [x] `actions/object-rotate-right` <- image-rotate-right-symbolic, object-rotate-right-symbolic (target has only 4 sizes, see P)
- [x] `actions/plugins` <- extension-symbolic, kt-plugins-symbolic, libpeas-plugin, libpeas-plugin-symbolic, plugins-symbolic, subsystem-symbolic, apps/preferences-plugin-symbolic
- [x] `actions/process-stop` <- irc-close-channel, irc-close-channel-symbolic, process-stop-symbolic
- [x] `actions/project-open` <- project-open-symbolic (target has only 3 sizes, see P)
- [x] `actions/quickopen` <- quickopen-symbolic
- [x] `actions/resource-group-new` <- resource-group-new-symbolic (target has only 3 sizes, see P)
- [x] `actions/run-build` <- Info-amarok, Info-amarok-symbolic, bqm-diff-symbolic, geany-build-symbolic, project_rebuild-symbolic, run-build-symbolic, emblems/emblem-system-symbolic
- [x] `actions/select-rectangular` <- inpainting, inpainting-symbolic, kdenlive-select-rects, kdenlive-select-rects-symbolic, select-rectangular-symbolic, tool_rect_selection-symbolic (target has only 3 sizes, see P)
- [x] `actions/show-menu` <- kt-show-statusbar, kt-show-statusbar-symbolic, show-dialogs, show-dialogs-symbolic, show-menu-symbolic

## A06: Aliases

- [x] `actions/swap-panels` <- swap-panels-symbolic
- [x] `actions/system-lock-screen` <- system-lock-screen-symbolic
- [x] `actions/system-log-out` <- math1, math1-symbolic, system-log-out-symbolic
- [x] `actions/system-shutdown` <- system-shutdown-symbolic
- [x] `actions/system-suspend` <- system-suspend-symbolic
- [x] `actions/system-suspend-hibernate` <- system-hibernate, system-hibernate-symbolic, system-suspend-hibernate-symbolic, xfsm-hibernate, xfsm-hibernate-symbolic
- [x] `actions/system-switch-user` <- system-switch-user-symbolic
- [x] `actions/tab-close` <- tab-close-symbolic (target has only 4 sizes, see P)
- [x] `actions/tab-detach` <- tab-detach-symbolic (target has only 3 sizes, see P)
- [x] `actions/tab-duplicate` <- gtk-tab-duplicate-symbolic, tab-duplicate-symbolic (target has only 3 sizes, see P)
- [x] `actions/tab-new` <- gtk-tab-new-symbolic, tab-new-symbolic (target has only 3 sizes, see P)
- [x] `actions/tab-new-background` <- tab-new-background-symbolic (target has only 3 sizes, see P)
- [x] `actions/table` <- cell_layout-symbolic, dissociatecell, dissociatecell-symbolic, labplot-spreadsheet-symbolic, table-symbolic, tool_cellformatting-symbolic, wizard_tabular-symbolic
- [x] `actions/tag` <- action-rss_tag-symbolic, gnumeric-object-label-symbolic, label-amarok-symbolic, label-symbolic, lastfm-tag, lastfm-tag-symbolic, tag-symbolic
- [x] `actions/tag-delete` <- tag-delete-symbolic, xml-attribute-delete, xml-attribute-delete-symbolic (target has only 3 sizes, see P)
- [x] `actions/tag-edit` <- tag-edit-symbolic (target has only 3 sizes, see P)
- [x] `actions/tag-new` <- tag-new-symbolic (target has only 3 sizes, see P)
- [x] `actions/tool_elliptical_selection` <- tool_elliptical_selection-symbolic (target has only 3 sizes, see P)
- [x] `actions/tools` <- tools-symbolic
- [x] `actions/tools-wizard` <- password-generate-symbolic, playlist-generator-symbolic, quickwizard-symbolic, special-effects-symbolic, tools-wizard-symbolic
- [x] `actions/torrents` <- torrents-symbolic (target has only 3 sizes, see P)
- [x] `actions/trash-empty` <- trash-empty-symbolic
- [x] `actions/view-choose` <- view-choose-symbolic
- [x] `actions/view-filter` <- dialog-filters-symbolic, filter-symbolic, gnumeric-autofilter-symbolic, view-filter-symbolic
- [x] `actions/view-fullscreen` <- view-fullscreen-symbolic
- [x] `actions/view-group` <- view-group-symbolic
- [x] `actions/view-hidden` <- gnumeric-column-hide-symbolic, gnumeric-row-hide-symbolic, hide_table_column-symbolic, hide_table_row-symbolic, hint, hint-symbolic, password-show-off-symbolic, view-hidden-symbolic, view-visible-off, view-visible-off-symbolic
- [x] `actions/view-left-close` <- view-left-close-symbolic
- [x] `actions/view-left-new` <- view-left-new-symbolic
- [x] `actions/view-list-details` <- view-list-details-symbolic, view-process-all-symbolic, view-tasks-all-symbolic
- [x] `actions/view-list-icons` <- view-list-icons-symbolic
- [x] `actions/view-list-tree` <- structure, structure-symbolic, view-list-tree-symbolic, view-process-all-tree-symbolic, view-process-tree-symbolic
- [x] `actions/view-media-lyrics` <- amarok_lyrics-symbolic, view-media-lyrics-symbolic
- [x] `actions/view-media-playlist` <- amarok_playlist-symbolic, itemize-symbolic, source-playlist, source-playlist-symbolic, source-smart-playlist, source-smart-playlist-symbolic, view-media-playlist-symbolic
- [x] `actions/view-presentation` <- beamerframe-symbolic, view-presentation-symbolic
- [x] `actions/view-preview` <- convert-symbolic, dvipng-symbolic, fileview-preview-symbolic, games-config-background-symbolic, graphics-symbolic, photo-symbolic, photos-amarok-symbolic, selection-make-bitmap-copy, selection-make-bitmap-copy-symbolic, view-preview-symbolic, viewimage-symbolic, x-shape-image-symbolic **[choose]** or `actions/convert`
- [x] `actions/view-refresh` <- amarok_playlist_refresh-symbolic, chronometer-reset-symbolic, collection-rescan-amarok-symbolic, gtk-convert, gtk-convert-symbolic, kt-change-tracker-symbolic, refactor-symbolic, refreshstructure-symbolic, system-reboot-symbolic, view-refresh-symbolic **[choose]** or `actions/chronometer-reset`, `actions/convert`, `actions/system-reboot`
- [x] `actions/view-right-close` <- view-right-close-symbolic
- [x] `actions/view-right-new` <- view-right-new-symbolic
- [x] `actions/view-sidetree` <- view-sidetree-symbolic
- [x] `actions/view-sort` <- view-sort-symbolic (target has only 3 sizes, see P)
- [x] `actions/view-sort-ascending` <- playlist-sort, playlist-sort-symbolic, sort_incr, sort_incr-symbolic, view-sort-ascending-symbolic (target has only 3 sizes, see P)
- [x] `actions/view-sort-descending` <- view-sort-descending-symbolic (target has only 3 sizes, see P)
- [x] `actions/view-split-left-right` <- view-split-left-right-symbolic
- [x] `actions/view-statistics` <- amarok_playcount-symbolic, dialog-memory, dialog-memory-symbolic, view-media-playcount-symbolic, view-statistics-symbolic
- [x] `actions/view-visible` <- gnumeric-column-unhide-symbolic, gnumeric-row-unhide-symbolic, gnumeric-visible-symbolic, mail-thread-watch-symbolic, password-show-on-symbolic, quickview-symbolic, show_table_column-symbolic, show_table_row-symbolic, view-visible-symbolic, visibility-symbolic
- [x] `actions/viewbib` <- mimetypes/text-x-bibtex, mimetypes/text-x-tex, mimetypes/viewbib (target has only 3 sizes, see P)
- [x] `actions/viewps` <- mimetypes/application-postscript, mimetypes/image-x-eps, mimetypes/viewps
- [x] `actions/window` <- project-development, project-development-symbolic, relation, relation-symbolic, window-symbolic
- [x] `actions/window-duplicate` <- window-duplicate-symbolic
- [x] `actions/window-new` <- window-new-symbolic
- [x] `actions/window-pin` <- pin-symbolic, window-pin-symbolic **[choose]** or `actions/pin`

## A07: Aliases

- [x] `actions/zoom-fit-best` <- auto-scale-all-symbolic, labplot-auto-scale-all-symbolic, labplot-zoom-select, labplot-zoom-select-symbolic, page-zoom, page-zoom-symbolic, sticky_zoom, sticky_zoom-symbolic, view-zoom-fit-symbolic, view_fit_to_page-symbolic, zoom-draw-symbolic, zoom-fit-best-symbolic, zoom-fit-drawing, zoom-fit-drawing-symbolic, zoom-fit-page-symbolic, zoom-fit-selection-symbolic, zoom-select-fit-symbolic, zoom-select-symbolic, zoom-selection, zoom-selection-symbolic
- [x] `actions/zoom-fit-height` <- auto-scale-y-symbolic, labplot-auto-scale-y-symbolic, labplot-zoom-select-y, labplot-zoom-select-y-symbolic, transform-scale-vertical, transform-scale-vertical-symbolic, view-zoom-fit-height-symbolic, zoom-fit-height-symbolic, zoom-select-y-symbolic
- [x] `actions/zoom-fit-width` <- auto-scale-x-symbolic, labplot-auto-scale-x-symbolic, labplot-zoom-select-x, labplot-zoom-select-x-symbolic, transform-scale-horizontal, transform-scale-horizontal-symbolic, view-zoom-fit-width-symbolic, zoom-fit-width-symbolic, zoom-select-x-symbolic
- [x] `actions/zoom-in` <- file-zoom-in, file-zoom-in-symbolic, view-zoom-in-symbolic, zoom-in-large, zoom-in-large-symbolic, zoom-in-symbolic (target has only 3 sizes, see P)
- [x] `actions/zoom-original` <- view-zoom-original-symbolic, zoom-all, zoom-all-symbolic, zoom-original-symbolic
- [x] `actions/zoom-out` <- file-zoom-out, file-zoom-out-symbolic, view-zoom-out-symbolic, zoom-out-large, zoom-out-large-symbolic, zoom-out-symbolic (target has only 3 sizes, see P)
- [x] `applets/weather-clouds-wind` <- actions/financial-forecast
- [x] `apps/ark` <- org.kde.ark
- [x] `apps/elisa` <- elisa-symbolic, org.kde.elisa
- [x] `apps/gwenview` <- org.kde.gwenview
- [x] `apps/kate` <- kate-symbolic
- [x] `apps/kdeapp` <- kde-symbolic
- [x] `apps/kdevelop` <- org.kde.kdevelop
- [x] `apps/kdiff3` <- org.kde.kdiff3
- [x] `apps/kfind` <- org.kde.kfind **[choose]** or `actions/search`
- [x] `apps/kget` <- kget-symbolic, org.kde.kget
- [x] `apps/kontact` <- org.kde.kontact
- [x] `apps/ksnapshot` <- accessories-screenshot-tool, org.xfce.screenshooter
- [x] `apps/ktorrent` <- ktorrent-symbolic, org.kde.ktorrent
- [x] `apps/kwalletmanager` <- org.kde.kwalletmanager5
- [x] `apps/kwrite` <- org.kde.kwrite
- [x] `apps/mail-client` <- internet-mail-symbolic, kmail-symbolic
- [x] `apps/plasma-mobile-phone` <- internet-telephony
- [x] `apps/system-run` <- actions/CVnamespace, actions/CVnamespace-symbolic, actions/gtk-execute, actions/gtk-execute-symbolic, actions/system-run-symbolic, actions/view-process-system-symbolic, places/folder-development, places/folder-development-symbolic **[choose]** or `actions/system-run`, `actions/view-process-system`
- [x] `apps/utilities-log-viewer` <- org.kde.kjournaldbrowser
- [x] `categories/applications-all` <- applications-all-symbolic
- [x] `categories/applications-development` <- applications-development-symbolic (target has only 4 sizes, see P)
- [x] `categories/applications-education` <- applications-education-symbolic (target has only 1 sizes, see P)
- [x] `categories/applications-education-language` <- applications-education-language-symbolic (target has only 1 sizes, see P)
- [x] `categories/applications-education-mathematics` <- applications-education-mathematics-symbolic (target has only 1 sizes, see P)
- [x] `categories/applications-engineering` <- applications-engineering-symbolic (target has only 1 sizes, see P)
- [x] `categories/applications-games` <- applications-games-symbolic **[choose]** or `preferences/preferences-desktop-gaming` (target has only 4 sizes, see P)
- [x] `categories/applications-graphics` <- applications-graphics-symbolic (target has only 4 sizes, see P)
- [x] `categories/applications-multimedia` <- applications-multimedia-symbolic (target has only 4 sizes, see P)
- [x] `categories/applications-office` <- applications-office-symbolic (target has only 1 sizes, see P)
- [x] `categories/applications-science` <- applications-science-symbolic (target has only 1 sizes, see P)
- [x] `categories/applications-utilities` <- applications-accessories-symbolic, applications-utilities-symbolic (target has only 4 sizes, see P)
- [x] `devices/audio-card` <- applets/internal
- [x] `devices/audio-headphones` <- actions/headphones, actions/headphones-symbolic, applets/headphone
- [x] `devices/audio-headset` <- applets/headset
- [x] `devices/audio-input-microphone` <- applets/microphone
- [x] `devices/camera-web` <- applets/webcam
- [x] `devices/drive-optical` <- actions/gtk-cdrom, actions/gtk-cdrom-symbolic, actions/step_object_Disk, actions/step_object_Disk-symbolic, actions/tools-media-optical-format, actions/tools-media-optical-format-symbolic **[choose]** or `devices/media-optical`, `devices/media-optical-dvd`
- [x] `devices/drive-partition` <- actions/financial-budget, actions/office-chart-pie, actions/office-chart-pie-symbolic
- [x] `devices/input-gamepad` <- places/folder-games, places/folder-games-symbolic
- [x] `devices/input-keyboard` <- actions/configure-shortcuts-symbolic, actions/help-keybord-shortcuts, actions/help-keybord-shortcuts-symbolic, actions/view-media-config, actions/view-media-config-symbolic
- [x] `devices/media-optical-audio` <- actions/tools-rip-audio-cd, actions/tools-rip-audio-cd-symbolic **[choose]** or `devices/media-optical-blu-ray`
- [x] `devices/media-optical-video` <- actions/tools-rip-video-cd, actions/tools-rip-video-cd-symbolic
- [x] `devices/media-write-cd` <- actions/tools-media-optical-burn, actions/tools-media-optical-burn-symbolic **[choose]** or `devices/media-write-dvd`
- [x] `devices/network-bluetooth` <- apps/preferences-system-bluetooth-symbolic
- [x] `devices/scanner` <- apps/scanner
- [x] `devices/smartphone` <- applets/handset
- [x] `devices/video-television` <- applets/tv
- [x] `emblems/rating` <- actions/star-new-symbolic
- [x] `mimetypes/application-vnd.sqlite3` <- application-sql, application-vnd.oasis.opendocument.database, application-x-kexiproject-sqlite, application-x-kexiproject-sqlite2, application-x-kexiproject-sqlite3, application-x-smb-server, libreoffice-database, libreoffice-oasis-database, text-x-sql
- [x] `mimetypes/application-x-cd-image` <- application-vnd.efi.iso, application-x-compressed-iso
- [x] `mimetypes/application-x-javascript` <- text-javascript, text-x-javascript
- [x] `mimetypes/audio-x-generic` <- audio-ac3, audio-x-aiff, audio-x-monkey
- [x] `mimetypes/image-png` <- video-x-mng
- [x] `mimetypes/image-x-generic` <- application-vnd.oasis.opendocument.image, application-x-egon

## A08: Aliases

- [x] `mimetypes/text-x-chdr` <- text-x-objchdr
- [x] `mimetypes/text-x-csharp` <- text-csharp
- [x] `mimetypes/text-x-csrc` <- text-x-objcsrc
- [x] `mimetypes/text-x-generic` <- text-x-katefilelist, text-x-lilypond, text-x-log, text-x-plain
- [x] `mimetypes/text-x-script` <- application-x-awk, text-x-generic.svapplication-x-awk, text-x-shellscript **[choose]** or `mimetypes/application-x-shellscript`
- [x] `mimetypes/text-x-scss` <- text-x-sass
- [x] `mimetypes/text-xml` <- application-vnd.google-earth.kml+xml, application-xslt+xml, text-rdf+xml, text-sgml, text-vnd.wap.wml, text-x-dtd, text-x-xslfo **[choose]** or `mimetypes/application-xsd`
- [x] `mimetypes/video-x-generic` <- application-vnd.rn-realmedia, application-x-mplayer2, audio-vn.rn-realmedia, audio-vnd.rn-realvideo, uri-mms, uri-mmst, uri-pnm, uri-rtspt, uri-rtspu, video-mp2t, video-vivo, video-vnd.rn-realvideo, video-wavelet, video-x-anim, video-x-flic, video-x-google-vlc-plugin, video-x-javafx
- [x] `mimetypes/viewpdf` <- actions/acrobat, actions/acrobat-symbolic, actions/dvipdf, actions/dvipdf-symbolic, actions/pdflatex, actions/pdflatex-symbolic, actions/ps2pdf, actions/ps2pdf-symbolic, actions/viewpdf, actions/viewpdf-symbolic
- [x] `mimetypes/x-kde-nsplugin-generated` <- application-vnd.openofficeorg.extension
- [x] `places/folder` <- folder-symbolic, stock_folder-symbolic, actions/folder-symbolic, mimetypes/inode-directory, mimetypes/inode-directory-symbolic
- [x] `places/folder-documents` <- document-multiple, document-multiple-symbolic, folder-documents-symbolic, actions/document-duplicate, actions/document-duplicate-symbolic, actions/document-multiple-symbolic, actions/edit-copy-symbolic, actions/edit-duplicate-symbolic, actions/msgid2msgstr-symbolic, actions/specific-setup-symbolic, emblems/emblem-documents-symbolic **[choose]** or `actions/document-multiple`, `actions/edit-copy`
- [x] `places/folder-download` <- folder-download-symbolic, folder-downloads-symbolic
- [x] `places/folder-favorites` <- favorites-symbolic, folder-favorites-symbolic, user-bookmarks-symbolic
- [x] `places/folder-flatpak` <- folder-flatpak-symbolic
- [x] `places/folder-music` <- folder-music-symbolic, folder-sound, folder-sound-symbolic, library-music, library-music-symbolic, emblems/emblem-music-symbolic
- [x] `places/folder-open` <- folder-open-symbolic
- [x] `places/folder-pictures` <- folder-image, folder-image-symbolic, folder-images, folder-images-symbolic, folder-picture, folder-picture-symbolic, folder-pictures-symbolic, emblems/emblem-photos-symbolic
- [x] `places/folder-publicshare` <- folder-public-symbolic, folder-publicshare-symbolic (target has only 4 sizes, see P)
- [x] `places/folder-remote` <- folder-html, folder-html-symbolic, folder-remote-symbolic, folder_html, folder_html-symbolic, actions/globe-symbolic, actions/internet-amarok-symbolic, actions/internet-services-symbolic, actions/kstars_xplanet-symbolic, actions/l2h, actions/l2h-symbolic, actions/tag-places, actions/tag-places-symbolic, actions/viewhtml, actions/viewhtml-symbolic, apps/internet-web-browser-symbolic, categories/applications-internet-symbolic, categories/applications-network-symbolic **[choose]** or `actions/globe`, `categories/applications-internet`, `categories/applications-network`, `mimetypes/text-html`, `preferences/preferences-system-network`
- [x] `places/folder-videos` <- folder-video, folder-video-symbolic, folder-videos-symbolic, emblems/emblem-videos-symbolic
- [x] `places/network-workgroup` <- network-server-symbolic, network-workgroup-symbolic **[choose]** or `places/network-server`
- [x] `places/start-here-kde` <- folder-activities, folder-activities-symbolic, start-here-kde-plasma-symbolic, start-here-kde-symbolic, start-here-symbolic
- [x] `places/user-desktop` <- desktop-symbolic, user-desktop-symbolic
- [x] `places/user-trash` <- user-trash-symbolic **[choose]** or `places/user-trash-full`
- [x] `places/user-trash-full` <- user-trash-full-symbolic
- [x] `preferences/financial-schedule` <- apps/calligraplan, apps/korganizer, apps/plan, apps/planner
- [x] `preferences/podcast-amarok` <- actions/podcast-amarok, actions/podcast-amarok-symbolic
- [x] `preferences/preferences-desktop-plasma` <- apps/plasma-symbolic
- [x] `preferences/preferences-desktop-theme-global-symbolic` <- actions/draw-brush-symbolic, actions/games-config-theme, actions/games-config-theme-symbolic, actions/gnumeric-brush, actions/gnumeric-brush-symbolic, actions/palette-symbolic, actions/tool_brush, actions/tool_brush-symbolic **[choose]** or `actions/draw-brush`
- [x] `preferences/preferences-kde-connect` <- apps/kdeconnect-symbolic
- [x] `preferences/preferences-other` <- categories/applications-other-symbolic **[choose]** or `categories/applications-all`
- [x] `preferences/preferences-system` <- apps/preferences-system **[choose]** or `preferences/preferences-desktop`
- [x] `preferences/preferences-system-backup` <- apps/kup-symbolic
- [x] `preferences/preferences-system-users-symbolic` <- actions/group-symbolic, actions/meeting-attending-symbolic, actions/resource-group-symbolic, actions/system-users-symbolic, actions/user-group-new-symbolic, actions/view-process-users-symbolic **[choose]** or `actions/system-users`, `actions/user-group-new` (target has only 4 sizes, see P)
- [x] `preferences/yast-users` <- actions/financial-payees (target has only 4 sizes, see P)
- [x] `status/audio-volume-high` <- actions/audio-symbolic, actions/player-volume, actions/player-volume-symbolic, applets/speaker
- [x] `status/audio-volume-muted` <- actions/player-volume-muted, actions/player-volume-muted-symbolic

## A09: Aliases

- [x] `status/battery-profile-balanced` <- actions/filename-bpm-amarok-symbolic, actions/kt-speed-limits-symbolic, actions/speedometer-symbolic **[choose]** or `actions/speedometer`
- [x] `status/changes-allow-symbolic` <- actions/document-decrypt-symbolic, actions/gpg-symbolic, actions/gpgsm-symbolic, actions/object-unlocked-symbolic, actions/unlock-symbolic, places/folder-unlocked, places/folder-unlocked-symbolic **[choose]** or `actions/document-decrypt`
- [x] `status/changes-prevent-symbolic` <- actions/document-encrypt-symbolic, actions/document-encrypted-symbolic, actions/gtk-authentication-symbolic, actions/kt-encrypted-symbolic, actions/lock-symbolic, actions/object-locked-symbolic **[choose]** or `actions/document-encrypted`, `actions/system-lock-screen`, `preferences/preferences-security`, `status/dialog-password`
- [x] `status/cloudstatus` <- places/folder-cloud, places/folder-cloud-symbolic, places/folder-dropbox, places/folder-dropbox-symbolic, places/folder-onedrive, places/folder-onedrive-symbolic, places/folder-owncloud, places/folder-owncloud-symbolic
- [x] `status/computer-fail-symbolic` <- actions/tools-report-bug-symbolic **[choose]** or `actions/tools-report-bug`, `status/script-error`
- [x] `status/content-loading-symbolic` <- actions/view-more-horizontal-symbolic
- [x] `status/crow-translate-tray` <- actions/language-chooser-symbolic, actions/set-language-symbolic, actions/translate, actions/translate-symbolic **[choose]** or `actions/language-chooser`, `actions/set-language`
- [x] `status/irc-channel-active` <- actions/irc-channel-active, actions/irc-channel-active-symbolic
- [x] `status/irc-channel-inactive` <- actions/irc-channel-inactive, actions/irc-channel-inactive-symbolic
- [x] `status/mail-attachment` <- actions/mail-attachment, actions/mail-attachment-symbolic, actions/mail-forward-attachment, actions/mail-forward-attachment-symbolic
- [x] `status/mail-read-symbolic` <- actions/mail-mark-read, actions/mail-mark-read-symbolic, actions/mail-read, actions/mail-read-symbolic
- [x] `status/mail-replied` <- actions/mail-replied, actions/mail-replied-symbolic
- [x] `status/mail-replied-symbolic` <- actions/mail-reply-sender, actions/mail-reply-sender-symbolic
- [x] `status/mail-unread` <- actions/gnumeric-link-email, actions/gnumeric-link-email-symbolic, actions/mail-mark-unread, actions/mail-mark-unread-symbolic, actions/mail-message, actions/mail-message-symbolic, actions/mail-unread, actions/mail-unread-symbolic, actions/postalcode, actions/postalcode-symbolic, actions/view-pim-mail, actions/view-pim-mail-symbolic
- [x] `status/mail-unread-new` <- actions/mail-mark-unread-new, actions/mail-mark-unread-new-symbolic, actions/mail-unread-new, actions/mail-unread-new-symbolic
- [x] `status/media-playlist-consecutive-symbolic` <- actions/media-playlist-repeat-amarok, actions/media-playlist-repeat-amarok-symbolic, actions/media-repeat-playlist-amarok, actions/media-repeat-playlist-amarok-symbolic **[choose]** or `status/media-playlist-consecutive-rtl`
- [x] `status/media-playlist-repeat` <- actions/media-playlist-repeat, actions/media-playlist-repeat-symbolic, actions/media-repeat-all, actions/media-repeat-all-symbolic, actions/start-over, actions/start-over-symbolic
- [x] `status/media-playlist-repeat-song` <- actions/media-playlist-repeat-song, actions/media-playlist-repeat-song-symbolic, actions/media-repeat-single, actions/media-repeat-single-symbolic, actions/media-repeat-track-amarok, actions/media-repeat-track-amarok-symbolic
- [x] `status/media-playlist-shuffle` <- actions/dynamic-amarok-symbolic, actions/media-playlist-shuffle-symbolic, actions/randomize-symbolic, actions/shuffle-symbolic, actions/x-clementine-shuffle-symbolic **[choose]** or `actions/media-playlist-shuffle`
- [x] `status/notification-active` <- actions/notification-active, actions/notification-active-symbolic
- [x] `status/notification-disabled` <- actions/notification-disabled, actions/notification-disabled-symbolic
- [x] `status/pidgin-tray-available` <- actions/im-user-online, actions/im-user-online-symbolic, actions/presence_online, actions/presence_online-symbolic
- [x] `status/pidgin-tray-away` <- actions/im-user-away, actions/im-user-away-symbolic, actions/presence_away, actions/presence_away-symbolic
- [x] `status/pidgin-tray-busy` <- actions/im-user-busy, actions/im-user-busy-symbolic
- [x] `status/pidgin-tray-invisible` <- actions/im-invisible-user, actions/im-invisible-user-symbolic
- [x] `status/pidgin-tray-offline` <- actions/im-user-offline, actions/im-user-offline-symbolic, actions/presence_offline, actions/presence_offline-symbolic
- [x] `status/process-working-symbolic` <- categories/applications-system-symbolic
- [x] `status/update-none` <- actions/system-upgrade-symbolic
- [x] `status/video-off` <- actions/kdenlive-hide-video, actions/kdenlive-hide-video-symbolic

## P: Existing names without all ten sizes

Not missing, but incomplete. Render the missing sizes from the existing master,
or redraw it if there is none, then complete the links.

- [x] `actions/activities`: complete, but these links lack sizes: diag_activity, umbrello_diagram_activity
- [x] `actions/align-horizontal-center`: complete, but these links lack sizes: object-align-horizontal-center-calligra
- [x] `actions/align-horizontal-left`: complete, but these links lack sizes: object-align-horizontal-left-calligra
- [x] `actions/align-horizontal-right`: complete, but these links lack sizes: object-align-horizontal-right-calligra
- [x] `actions/application-exit`: complete, but these links lack sizes: dialog-close, geany-close-all, gtk-close, gtk-quit, kontes_close, tab-close, tab-close-other, window-close
- [x] `actions/archive-extract`: complete, but these links lack sizes: ktnef_extract_all_to, ktnef_extract_to
- [x] `actions/code-context`: complete, but these links lack sizes: format-text-code, verb, verbatim
- [x] `actions/combined_fragment`: complete, but these links lack sizes: kt-chunks
- [x] `actions/copy-coordinates`: missing 512, 128, 96, 64, 24, 22, 16; links: copy-coordinates-symbolic
- [x] `actions/dashboard-show`: missing 512, 128, 96, 64, 24, 22, 16; links: dashboard-show-symbolic
- [x] `actions/database-change-key`: missing 512, 128, 96, 64, 24, 22, 16; links: database-change-key-symbolic
- [x] `actions/database-index`: missing 512, 128, 96, 64, 24, 22, 16; links: database-index-symbolic
- [x] `actions/dblatex`: missing 512, 128, 96, 64, 24, 22, 16; links: dblatex-symbolic
- [x] `actions/deep-history`: missing 512, 128, 96, 64, 24, 22, 16; links: shallow-history, view-history, edit-undo-history, edit-undo-history-symbolic, shallow-history-symbolic, view-history-symbolic, deep-history-symbolic
- [x] `actions/delete-comment`: missing 512, 128, 96, 64, 24, 22, 16; links: delete-comment-symbolic, gnumeric-comment-delete, gnumeric-comment-delete-symbolic
- [x] `actions/dialog-messages`: complete, but these links lack sizes: imagecomment, output_win
- [x] `actions/document-close`: missing 512, 128, 96, 64, 24, 22, 16; links: document-close-symbolic
- [x] `actions/document-decrypt`: missing 512, 128, 96, 64, 24, 22, 16; links: document-decrypt-symbolic
- [x] `actions/document-edit`: missing 512, 128, 96, 64, 24, 22, 16; links: document-edit-sign, document-sign, document-edit-sign-symbolic, document-edit-symbolic, document-sign-symbolic, filename-composer-amarok, filename-composer-amarok-symbolic
- [x] `actions/document-encrypted`: missing 512, 128, 96, 64, 24, 22, 16; links: document-encrypt, document-encrypt-symbolic, document-encrypted-symbolic
- [x] `actions/document-export`: missing 512, 128, 96, 64, 24, 22; links: document-export-ocal, document-export-table, document-export-ocal-symbolic, document-export-symbolic, document-export-table-symbolic, export-symbolic
- [x] `actions/document-import`: missing 512, 128, 96, 64, 24, 22; links: document-import-ocal, albumfolder-importimages, albumfolder-importimages-symbolic, document-import-ocal-symbolic, document-import-symbolic, media-import-audio-cd, media-import-audio-cd-symbolic
- [x] `actions/document-multiple`: missing 512, 128, 96, 64, 24, 22, 16; links: documentation, documentation-symbolic, document-multiple-symbolic, places/document-multiple, places/document-multiple-symbolic
- [x] `actions/document-open-recent`: missing 512, 128, 96, 64, 24, 22, 16; links: document-open-recent-symbolic
- [x] `actions/document-open-remote`: missing 512, 128, 96, 64, 24, 22, 16; links: document-open-remote-symbolic
- [x] `actions/document-print-direct`: missing 512, 128, 96, 64, 24, 22, 16; links: document-print-direct-symbolic
- [x] `actions/document-save-all`: missing 512, 128, 96, 64, 24, 22, 16; links: document-save-all-symbolic, geany-save-all, geany-save-all-symbolic
- [x] `actions/document-save-as`: missing 512, 128, 96, 64, 24, 22, 16; links: document-save-as-symbolic
- [x] `actions/document-send`: missing 512, 128, 96, 64, 24, 22, 16; links: document-send-symbolic
- [x] `actions/document-share`: missing 512, 128, 96, 64, 24, 22, 16; links: document-share-symbolic, send-to-symbolic, umbrello_diagram_collaboration, umbrello_diagram_collaboration-symbolic, emblems/emblem-shared-symbolic
- [x] `actions/download`: missing 512, 128, 96, 64, 24, 22, 16; links: download-symbolic
- [x] `actions/download-later`: missing 512, 128, 96, 64, 24, 22, 16; links: download-later-symbolic, mail-download-later, mail-download-later-symbolic
- [x] `actions/draw-brush`: missing 512, 128, 96, 64, 24, 22, 16; links: draw-brush-symbolic, gnumeric-brush, gnumeric-brush-symbolic, tool_brush, tool_brush-symbolic
- [x] `actions/draw-path`: complete, but these links lack sizes: createpath
- [x] `actions/draw-rectangle`: complete, but these links lack sizes: rectangle-shape, tool_rectangle
- [x] `actions/edit-clear-all`: missing 512, 128, 96, 64, 24, 22, 16; links: edit-clear, edit-clear-list, edit-clear-locationbar-rtl, gtk-clear, document-cleanup, document-cleanup-symbolic, edit-clear-all-symbolic, edit-clear-list-symbolic, edit-clear-locationbar-rtl-symbolic, edit-clear-rtl-symbolic, edit-clear-symbolic, edit-clear-symbolic-rtl, gtk-clear-symbolic
- [x] `actions/edit-clear-history`: missing 512, 128, 96, 64, 24, 22, 16; links: edit-clear-history-symbolic
- [x] `actions/edit-comment`: missing 512, 128, 96, 64, 24, 22, 16; links: edit-comment-symbolic
- [x] `actions/edit-copy`: missing 512, 128, 96, 64, 24, 22; links: edit-duplicate, msgid2msgstr, specific-setup, edit-copy-symbolic, edit-duplicate-symbolic, msgid2msgstr-symbolic, specific-setup-symbolic
- [x] `actions/edit-cut`: missing 512, 128, 96, 64, 24, 22; links: edit-cut-symbolic
- [x] `actions/edit-find-mail`: missing 512, 128, 96, 64, 24, 22, 16; links: edit-find-mail-symbolic
- [x] `actions/edit-find-user`: missing 512, 128, 96, 64, 24, 22, 16; links: edit-find-user-symbolic
- [x] `actions/edit-image`: missing 512, 128, 96, 64, 24, 22, 16; links: kdenlive-select-images, tool_imageeffects, edit-image-symbolic, kdenlive-select-images-symbolic, tool_imageeffects-symbolic
- [x] `actions/edit-move`: missing 512, 128, 96, 64, 24, 22, 16; links: edit-move-symbolic
- [x] `actions/edit-rename`: missing 512, 128, 96, 64, 24, 22, 16; links: edit-select-text, edit-rename-symbolic, edit-select-text-symbolic
- [x] `actions/edit-reset`: complete, but these links lack sizes: circular-arrow-shape
- [x] `actions/edit-select-all`: missing 512, 128, 96, 64, 24, 22; links: edit-select-all-symbolic, region, region-symbolic
- [x] `actions/edit-select-invert`: missing 512, 128, 96, 64, 24, 22; links: edit-select-invert-symbolic, tag-reset, tag-reset-symbolic
- [x] `actions/edit-select-lasso`: missing 512, 128, 96, 64, 24, 22, 16; links: tool_free_form_selection, edit-select-lasso-symbolic, tool_free_form_selection-symbolic
- [x] `actions/edit-select-none`: missing 512, 128, 96, 64, 24, 22; links: edit-select-none-symbolic
- [x] `actions/expand`: missing 512, 128, 96, 64, 24, 22, 16; links: expand-symbolic
- [x] `actions/format-text-bold`: missing 512, 128, 96, 64, 24, 22, 16; links: format-text-bold-symbolic, gtk-bold, gtk-bold-symbolic, strong, strong-symbolic
- [x] `actions/format-text-underline`: missing 512, 128, 96, 64, 24, 22, 16; links: format-text-underline-symbolic
- [x] `actions/globe`: missing 512, 128, 96, 64, 24, 22, 16; links: internet-amarok, internet-services, kstars_xplanet, globe-symbolic, internet-amarok-symbolic, internet-services-symbolic, kstars_xplanet-symbolic
- [x] `actions/help-contents`: complete, but these links lack sizes: help-contextual
- [x] `actions/help-whatsthis`: missing 512, 128, 96, 64, 24, 22, 16; links: help-whatsthis-symbolic
- [x] `actions/kdenlive-composite`: complete, but these links lack sizes: composite-track-on
- [x] `actions/kdenlive-no-composite`: complete, but these links lack sizes: composite-track-off
- [x] `actions/kt-queue-manager`: missing 512, 128, 96, 64, 24, 22, 16; links: kt-queue-manager-symbolic
- [x] `actions/labplot-xy-plot-two-axes`: missing 512, 128, 96, 64, 24, 22; links: labplot-xy-plot-two-axes-symbolic
- [x] `actions/language-chooser`: missing 512, 128, 96, 64, 24, 22, 16; links: languages, qa, languages-symbolic, qa-symbolic, language-chooser-symbolic
- [x] `actions/link`: missing 512, 128, 96, 64, 24, 22, 16; links: edit-link, tag-assigned, edit-link-symbolic, link-symbolic, tag-assigned-symbolic, mimetypes/application-x-ms-shortcut
- [x] `actions/media-default-album`: missing 512, 128, 96, 64, 48, 32, 24, 22, 16
- [x] `actions/media-playlist-shuffle`: missing 512, 128, 96, 64, 24, 22, 16; links: dynamic-amarok, randomize, shuffle, x-clementine-shuffle, dynamic-amarok-symbolic, media-playlist-shuffle-symbolic, randomize-symbolic, shuffle-symbolic, x-clementine-shuffle-symbolic
- [x] `actions/object-rotate-left`: missing 512, 128, 96, 64, 24, 22; links: image-rotate-left-symbolic, object-rotate-left-symbolic
- [x] `actions/object-rotate-right`: missing 512, 128, 96, 64, 24, 22; links: image-rotate-right-symbolic, object-rotate-right-symbolic
- [x] `actions/office-chart-line`: missing 512, 128, 96, 64, 24, 22; links: office-chart-line-symbolic
- [x] `actions/project-open`: missing 512, 128, 96, 64, 24, 22, 16; links: project-open-symbolic
- [x] `actions/scriptnew`: missing 512, 128, 96, 64, 24, 22, 16; links: new-command-alarm, new-command-alarm-symbolic, scriptnew-symbolic
- [x] `actions/select-rectangular`: missing 512, 128, 96, 64, 24, 22, 16; links: tool_rect_selection, inpainting, inpainting-symbolic, kdenlive-select-rects, kdenlive-select-rects-symbolic, select-rectangular-symbolic, tool_rect_selection-symbolic
- [x] `actions/set-language`: missing 512, 128, 96, 64, 24, 22, 16; links: set-language-symbolic
- [x] `actions/speedometer`: missing 512, 128, 96, 64, 24, 22, 16; links: filename-bpm-amarok, kt-speed-limits, filename-bpm-amarok-symbolic, kt-speed-limits-symbolic, speedometer-symbolic
- [x] `actions/system-run`: missing 512, 128, 96, 64, 24, 22, 16; links: system-run-symbolic
- [x] `actions/system-users`: missing 512, 128, 96, 64, 24, 22, 16; links: group, meeting-attending, resource-group, view-process-users, group-symbolic, meeting-attending-symbolic, resource-group-symbolic, system-users-symbolic, view-process-users-symbolic
- [x] `actions/tab-detach`: missing 512, 128, 96, 64, 24, 22, 16; links: tab-detach-symbolic
- [x] `actions/tab-duplicate`: missing 512, 128, 96, 64, 24, 22, 16; links: gtk-tab-duplicate, gtk-tab-duplicate-symbolic, tab-duplicate-symbolic
- [x] `actions/tab-new`: missing 512, 128, 96, 64, 24, 22, 16; links: gtk-tab-new, gtk-tab-new-symbolic, tab-new-symbolic
- [x] `actions/tab-new-background`: missing 512, 128, 96, 64, 24, 22, 16; links: tab-new-background-symbolic
- [x] `actions/tag-delete`: missing 512, 128, 96, 64, 24, 22, 16; links: tag-delete-symbolic, xml-attribute-delete, xml-attribute-delete-symbolic
- [x] `actions/tag-edit`: missing 512, 128, 96, 64, 24, 22, 16; links: tag-edit-symbolic
- [x] `actions/tag-new`: missing 512, 128, 96, 64, 24, 22, 16; links: tag-new-symbolic
- [x] `actions/tool-animator`: missing 512, 128, 96, 64, 24, 22, 16; links: tool-animator-symbolic
- [x] `actions/tool_elliptical_selection`: missing 512, 128, 96, 64, 24, 22, 16; links: tool_elliptical_selection-symbolic
- [x] `actions/tools-report-bug`: missing 512, 128, 96, 64, 24, 22, 16; links: tools-report-bug-symbolic
- [x] `actions/tools-wizard`: complete, but these links lack sizes: password-generate, playlist-generator, quickwizard
- [x] `actions/torrents`: missing 512, 128, 96, 64, 24, 22, 16; links: torrents-symbolic
- [x] `actions/user-group-new`: missing 512, 128, 96, 64, 24, 22, 16; links: resource-group-new, resource-group-new-symbolic, user-group-new-symbolic
- [x] `actions/view-preview`: complete, but these links lack sizes: dvipng, fileview-preview, games-config-background, graphics, photo, photos-amarok, viewimage, x-shape-image
- [x] `actions/view-process-system`: missing 512, 128, 96, 64, 24, 22, 16; links: view-process-system-symbolic
- [x] `actions/view-sort`: missing 512, 128, 96, 64, 24, 22, 16; links: view-sort-symbolic
- [x] `actions/view-sort-ascending`: missing 512, 128, 96, 64, 24, 22, 16; links: playlist-sort, playlist-sort-symbolic, sort_incr, sort_incr-symbolic, view-sort-ascending-symbolic
- [x] `actions/view-sort-descending`: missing 512, 128, 96, 64, 24, 22, 16; links: view-sort-descending-symbolic
- [x] `actions/zoom-fit-best`: complete, but these links lack sizes: view_fit_to_page
- [x] `actions/zoom-in`: missing 512, 128, 96, 64, 24, 22, 16; links: file-zoom-in, file-zoom-in-symbolic, view-zoom-in-symbolic, zoom-in-large, zoom-in-large-symbolic, zoom-in-symbolic
- [x] `actions/zoom-out`: missing 512, 128, 96, 64, 24, 22, 16; links: file-zoom-out, file-zoom-out-symbolic, view-zoom-out-symbolic, zoom-out-large, zoom-out-large-symbolic, zoom-out-symbolic
- [x] `apps/office-address-book`: complete, but these links lack sizes: actions/tag-addressbook, actions/viewbib
- [x] `categories/applications-all`: complete, but these links lack sizes: applications-other
- [x] `categories/applications-education`: missing 512, 128, 96, 64, 48, 32, 24, 22, 16; links: applications-education-symbolic
- [x] `categories/applications-education-language`: missing 512, 128, 96, 64, 48, 32, 24, 22, 16; links: applications-education-language-symbolic
- [x] `categories/applications-education-mathematics`: missing 512, 128, 96, 64, 48, 32, 24, 22, 16; links: applications-education-mathematics-symbolic
- [x] `categories/applications-engineering`: missing 512, 128, 96, 64, 48, 32, 24, 22, 16; links: applications-engineering-symbolic
- [x] `categories/applications-games`: missing 512, 128, 96, 64, 24, 22; links: applications-games-symbolic
- [x] `categories/applications-graphics`: missing 512, 128, 96, 64, 24, 22; links: applications-graphics-symbolic
- [x] `categories/applications-internet`: missing 512, 128, 96, 64, 24, 22; links: applications-internet-symbolic
- [x] `categories/applications-multimedia`: missing 512, 128, 96, 64, 24, 22; links: applications-multimedia-symbolic
- [x] `categories/applications-network`: missing 512, 128, 96, 64, 24, 22; links: applications-network-symbolic
- [x] `categories/applications-office`: missing 512, 128, 96, 64, 48, 32, 24, 22, 16; links: applications-office-symbolic
- [x] `categories/applications-science`: missing 512, 128, 96, 64, 48, 32, 24, 22, 16; links: applications-science-symbolic
- [x] `categories/applications-utilities`: missing 512, 128, 96, 64, 24, 22; links: applications-accessories, applications-development, applications-accessories-symbolic, applications-development-symbolic, applications-utilities-symbolic
- [x] `devices/scanner`: complete, but these links lack sizes: apps/org.kde.skanlite, apps/skanlite
- [x] `emblems/emblem-shared`: missing 512, 128, 96, 64, 48, 32, 24, 22, 16
- [x] `mimetypes/application-x-executable`: complete, but these links lack sizes: apps/xorg
- [x] `mimetypes/text-html`: complete, but these links lack sizes: application-relaxng
- [x] `mimetypes/text-x-patch`: complete, but these links lack sizes: apps/kompare
- [x] `places/folder-publicshare`: missing 512, 128, 96, 64, 24, 22; links: folder-public, folder-public-symbolic, folder-publicshare-symbolic
- [x] `preferences/preferences-cryptography`: missing 512, 128, 96, 64, 24, 22; links: preferences-desktop-cryptography
- [x] `preferences/preferences-desktop`: missing 512, 128, 96, 64, 24, 22; links: preferences
- [x] `preferences/preferences-desktop-accessibility`: missing 512, 128, 96, 64, 24, 22; links: kaccess, preferences-desktop-accessibility-symbolic
- [x] `preferences/preferences-desktop-color`: missing 512, 128, 96, 64, 24, 22
- [x] `preferences/preferences-desktop-default-applications`: missing 512, 128, 96, 64, 24, 22
- [x] `preferences/preferences-desktop-filetype-association`: missing 512, 128, 96, 64, 24, 22
- [x] `preferences/preferences-desktop-gaming`: missing 512, 128, 96, 64, 24, 22
- [x] `preferences/preferences-desktop-keyboard`: missing 512, 128, 96, 64, 24, 22; links: yast-keyboard
- [x] `preferences/preferences-desktop-locale`: missing 512, 128, 96, 64, 24, 22; links: amarok_change_language, preferences-desktop-locale-symbolic, yast-language
- [x] `preferences/preferences-desktop-mouse`: missing 512, 128, 96, 64, 24, 22
- [x] `preferences/preferences-desktop-multimedia`: missing 512, 128, 96, 64, 24, 22; links: mediacontrol
- [x] `preferences/preferences-desktop-peripherals`: missing 512, 128, 96, 64, 24, 22
- [x] `preferences/preferences-desktop-tablet`: missing 512, 128, 96, 64, 24, 22
- [x] `preferences/preferences-desktop-text-to-speech`: complete, but these links lack sizes: apps/kmouth
- [x] `preferences/preferences-desktop-theme`: missing 512, 128, 96, 64, 24, 22; links: preferences-desktop-plasma-theme, preferences-desktop-wallpaper
- [x] `preferences/preferences-desktop-user`: missing 512, 128, 96, 64, 24, 22
- [x] `preferences/preferences-devices-printer`: missing 512, 128, 96, 64, 24, 22; links: yast-printer
- [x] `preferences/preferences-devices-scanner`: missing 512, 128, 96, 64, 24, 22; links: preferences-devices-scanner-symbolic, yast-scanner
- [x] `preferences/preferences-security-firewall`: complete, but these links lack sizes: yast-firewall
- [x] `preferences/preferences-system-network-sharing`: missing 512, 128, 96, 64, 24, 22; links: preferences-system-network-share, preferences-system-network-share-windows, yast-nfs, yast-samba-client
- [x] `preferences/preferences-system-power-management`: complete, but these links lack sizes: kded5
- [x] `preferences/system-users`: missing 512, 128, 96, 64, 24, 22; links: preferences-system-users, preferences-system-users-symbolic, yast-users, actions/financial-payees
