# KDE Plasma Luna
Windows Xp Luna theme pack for KDE Plasma

![KDE Luna Screenshot](./Screenshot-1.jpg)

# Features
 - Desktop theme as close as possible to Windows Xp colours/style
 - Custom overriden QML ui files to better adapt to the theme needs
 - HiDpi ready
 - Manually traced the original raster icons to SVGs to create higher resolution ones for HiDpi displays. Used original svgs (with modifications) where found (eg. windows XP flash tour)
 - New icons that Windows Xp did not have, with style close to the original

# Installation
* **Important!** Backup your files before doing anything. We do not hold responsibility for any data loss.
* **Note:** This theme uses modified QML ui files to override certain parts of the desktop apperance. While you use this theme, other themes that use the standard KDE Plasma QML files will not work correctly. If you wish to change theme, disable the UI override (see bellow)
1. Backup your files if anything goes really wrong
2. Install [Kvantum](https://github.com/tsujan/Kvantum)
3. Copy anything inside [home/dot-config](./home/dot-config) to your `~/.config/`
4. Copy anything inside [home/dot-local](./home/dot-local) to your `~/.local/`. **Attention!** If you already have a theme that overrides certain parts of the UI, please back the folders that are about to be replaced (if applicable).
5. Switch your theme to Luna from KDE Settings and the application style to Kvantum
6. (Optional) To switch Start button text to your own, edit to the file `~/.local/share/plasma/plasmoids/org.kde.plasma.kickoff/contents/ui/Kickoff.qml` at line 63 `property string buttonText: "start"`. Change `"start"` to `"your own text"`.
7. (Optional) Iinstall ms fonts (Tahoma, Trebuchet MS, Franklin Gothic)

# Disabling the UI Override (to use other themes)
1. Rename the `~/.local/kwin/aurorae` folder to something else to prevent KDE Plasma from loading the window decoration override
2. Rename the `~/.local/plasma/plasmoids/` folder to something else to prevent KDE Plasma from loading the plasmoids overrides
3. Rename the `~/.local/plasma/shells/` folder to something else to prevent KDE Plasma from loading the desktop overrides

To revert the above, simply give the folders their original names back.

# Uninstallation
If anything goes wrong (like crashes) or you simply don't want it anymore do the following:

1. Delete folder `~/.local/kwin/aurorae`
2. Delete folder `~/.local/plasma/plasmoids/`
3. Delete folder `~/.local/plasma/shells/`
4. Delete folder `~./local/plasma/desktoptheme/Luna/`
5. Delete folder `~./local/plasma/look-and-feel/Luna/`
6. Delete file `~/.local/color-schemes/Luna.colors`
7. Delete folder `~/.local/icons/Luna/`
8. Delete folder `~/.local/aurorae/themes/Luna/`
9. Delete folder `~/.config/Kvantum/Luna`
10. Uninstall Kvantum if you don't need it

# SVG Icon contribution guide lines

> **AI agents / new icons:** follow the complete, authoritative workflow in [instructions/icon-generation.md](instructions/icon-generation.md) — it complements the shadow table below with the official Microsoft *Creating Windows XP Icons* guidance (perspective, outlines, object limits), required file set, and verification checklist. The values below are retained for reference.

- shadows are applied with Krita layer styles:
 - Colour: either #0d1a33 or #000000
 - Angle 135
- 16x16
 - Content: 14x14
 - Shadow:
  - Distance: 2px
  - Opacity: 90%
  - Size: 2px
- 22x22
 - Content: 21x21
 - Shadow:
  - Distance: 2px
  - Opacity: 90%
  - Size: 2px
- 32x32
 - Content: 30x30
 - Shadow:
  - Distance: 2px
  - Opacity: 90%
  - Size: 2px
- 48x48
 - Content: 46x46
 - Shadow:
  - Opacity: 90%
  - Distance: 2px
  - Size: 2px
- 64x64
 - Content: 61x61
 - Shadow:
  - Opacity: 90%
  - Distance: 2px
  - Size: 3px
- 96x96
 - Content: 93x93
 - Shadow:
  - Opacity: 80%
  - Distance: 3px
  - Size: 4px
- 128x128
 - Content: 122x122
 - Shadow:
  - Opacity: 90%
  - Distance: 3px
  - Size: 4px
- 256x256
 - Content: 246x246
 - Shadow:
  - Opacity: 90%
  - Distance: 5px
  - Size: 8px
- 512x512
 - Content: 496x496
 - Shadow:
  - Opacity: 90%
  - Distance: 12px
  - Size: 16px

- Internal shadows are +0.75 +0.75 23% blur
- For SVG (48px): +1x +0.75y 20% blur 83% opacity
# Known Issues
 - Emojis are removed from window titles. It causes crashes to Kwin. This a known QT [bug](https://bugreports.qt.io/browse/QTBUG-82311)

# AI usage
Parts of this repository were written with AI tools: the agent instructions and icon tooling under `instructions/`, plus `AGENTS.md` and `CLAUDE.md` (Claude Code, Claude Opus 5.5). The `status/user-*` status icons (online, away, busy, idle, invisible, offline, not-tracked), 112 `status/network-*` icons (mobile technology, locked, limited, off, Bluetooth and wired states), 69 `battery-*` icons (power profiles and UPS), 134 further status icons (input methods, updates, sync states, tray icons and others), 153 `applets` icons (`weather-*`, `osd-*`, the Plasma applets and user pictures of batch D19 and the window effects of batch D20) and the 16 px `weather-clouds-wind`, 46 `devices` icons (audio, cameras, drives, optical media, keys, phones, sockets and others), 69 `preferences` icons (servers, web browser, windows, desktop, virtualisation and others), 54 `places` icons (coloured folders, folders with an object, mail trays, the KDE neon logo), `applications-education-science`, 28 `actions/mail-*` icons (reply, forward, sign, encrypt, mark and others), 34 navigation and view-control `actions` icons (`go-*`, `page-*`, `pan-*`, `sidebar-*`, handles and overflow menus), 33 view and zoom `actions` icons (`view-*`, `zoom-*`, `zone-*`), 45 document, folder, list and tag `actions` icons (`document-*`, `folder-*`, `dialog-*`, `quickopen-*` and others), 53 media and audio `actions` icons (`media-*`, `filename-*`, `minuet-*`, `smiley-*` and others), 52 text formatting `actions` icons (`format-*`, `text-*`, `font-*` and others), 50 editing and inserting `actions` icons (`edit-*`, `insert-*`, `xml-*` and others), 52 window, session and system `actions` icons (`window-*`, `system-*`, `help-donate-*` and others), 37 calendar and PIM `actions` icons (`view-calendar-*`, `view-time-schedule-*` and others), 10 certificate and barcode `actions` icons (`view-certificate-*`, `view-barcode*`), 48 finance `actions` icons (`view-financial-*`, `view-institution*`, `skrooge_*` and others), 27 version control and debugging `actions` icons (`vcs-*`, `debug-*` and others), 26 flag, game and messaging `actions` icons (`flag-*`, `games-*`, `im-*`, `irc-*` and others), 28 table and border `actions` icons (`format-border-*`, `gnumeric-*` and others), 25 more table `actions` icons (`gnumeric-*`, `mergecell*` and others), 49 chart `actions` icons (`labplot-*`, `office-chart-*` and others), 37 drawing `actions` icons (`draw-*` and others), 36 layer and paint `actions` icons (`layer-*`, `paint-*`, `stroke-*` and others), 33 node and object `actions` icons (`format-*-node`, `node-*`, `object-*` and others), 35 path and object `actions` icons (`path-*`, `object-*`, `selection-*` and others), 36 distribution and snapping `actions` icons (`distribute-*`, `escape-direction-*`, `snap-*` and others), 33 snapping and transformation `actions` icons (`snap-*`, `transform-*`, `trim-*`), 33 photo and image effect `actions` icons (`preview-*`, `depth*`, `pixelate` and others), 29 Kdenlive and timeline `actions` icons (`kdenlive-*`, `keyframe-*`, `timeline-*`), 47 astronomy, map, physics and Krusader `actions` icons (`kstars_*`, `map-*`, `step_object_*`, `kr_*` and others), 29 other `actions` icons (UML shapes, `mode*`, `error*`, `formula` and others), 26 more `actions` icons (`next*`, `prev*`, `warn*`, `texlion` and others), 32 `emotes` icons, 146 file type icons (`mimetypes/`, batches D11 to D14), 152 application icons (`apps/`, batches D15 to D18), 20 code editor `actions` icons (`find-forward`, `find-backward`, `group-by-*`, `bulb-*`, `clipboard-diff`, `match-case` and others), 53 `status` icons (`process-*`, `camera-video-off`, `level-*`, `shield`, `security-info`, `security-unknown`), 324 logos of development tools in `apps` (`clion`, `intellij-idea`, `pycharm` and others), 1423 more `actions` icons (`window-pane-*`, `window-popup-*`, `profile*`, `radar`, `rerun`, `bug-disabled`, `method-*` and others), `places/folder-module`, `places/folder-annotation`, `places/folder-edit`, `places/folder-green-build`, `places/folder-orange-module`, `places/folder-globe-remove`, `places/folder-blue-build`, `places/folder-orange-build`, `places/folder-extracted`, `places/folder-test`, `places/folder-function`, `places/folder-server`, `places/folder-scroll`, `places/folder-assembly`, `places/folder-run`, `places/folder-filter`, `places/folder-diff`, `places/folder-link`, `places/folder-package-diff`, `places/folder-package-off`, `places/folder-tar-diff`, `places/folder-tar-off`, `places/folder-tools`, `places/folder-wand`, `places/folder-variable`, `places/folder-shader`, `places/folder-game`, `mimetypes/file-locked`, `mimetypes/file-ignored`, `mimetypes/file-user`, `mimetypes/http-file`, `mimetypes/interface-file`, `mimetypes/java-web-file`, `mimetypes/json-schema`, `mimetypes/profile-file`, `mimetypes/regex-file`, `mimetypes/assembly-file`, `mimetypes/outline-file`, `mimetypes/script-test`, `mimetypes/script-plug`, `mimetypes/document-table`, `mimetypes/json-key`, `mimetypes/schema-link`, `mimetypes/document-camera`, `mimetypes/mustache-file`, `mimetypes/xslt-file`, `mimetypes/xpath-file`, `mimetypes/schema-add`, `mimetypes/fs-source-file`, `mimetypes/fs-script-file`, `mimetypes/fs-signature-file`, `mimetypes/assembly-file-link`, `mimetypes/event-file`, `mimetypes/binary-bug`, `mimetypes/cs-script-file`, `mimetypes/assembly-file-add`, `mimetypes/assembly-file-error`, `mimetypes/assembly-file-search`, `mimetypes/assembly-file-diff`, `mimetypes/library-add`, `mimetypes/document-tag`, `mimetypes/document-window`, `mimetypes/vb-source-file`, `mimetypes/fs-project-file`, `mimetypes/vb-project-file`, `mimetypes/cs-project-file-clock`, `mimetypes/fs-project-file-clock`, `mimetypes/vb-project-file-clock`, `mimetypes/library-warning`, `mimetypes/library-lock`, `mimetypes/document-scope`, `mimetypes/document-placeholder`, `mimetypes/document-wand`, `mimetypes/document-compass`, `mimetypes/project-software`, `mimetypes/document-shortcut`, `mimetypes/js-source-file`, `mimetypes/ts-source-file`, `mimetypes/shader-file`, `mimetypes/library-remove`, `mimetypes/archive-wheel`, `mimetypes/document-wheel`, `mimetypes/document-plugin`, `places/folder-wheel`, `devices/server-disc`, `devices/server-go`, `status/shield-link`, `status/virtual-machines-stopped`, `mimetypes/json-wheel`, `mimetypes/json-wheel-blue`, `mimetypes/list-wheel`, `devices/server-clock`, `devices/server-warning`, `devices/server-go-off`, `devices/hard-disk-claim`, `devices/hard-disk-gear`, `status/shield-user`, `mimetypes/cmake-bug`, `mimetypes/cmake-refresh`, `mimetypes/makefile-refresh`, `devices/computer-bug`, `devices/cpu-refresh`, 4 `devices/game-controller-*`, `mimetypes/json-package`, `mimetypes/ts-source-file-gear`, `mimetypes/ts-source-file-gear-off`, `mimetypes/list-package`, `mimetypes/kotlin-convert`, `mimetypes/document-clock`, `mimetypes/list-wand`, `mimetypes/go-module`, `mimetypes/go-lock`, `mimetypes/go-workspace`, `mimetypes/rust-refresh`, `mimetypes/xml-java`, `mimetypes/xml-bean`, `mimetypes/changelog-add`, `mimetypes/changelog-move`, `mimetypes/changelog-star`, `places/folder-python`, `places/folder-refresh`, `status/shield-cancel`, `status/shield-red-hourglass`, `status/shield-green-hourglass`, `status/shield-refresh`, `devices/monitor-server`, `devices/server-monitor`, `places/folder-axes`, `places/folder-cube`, `places/folder-event`, `places/folder-go`, `places/folder-plugin`, `mimetypes/document-android`, `devices/smartwatch`, `devices/cellphone-run`, `devices/cellphone-search`, `devices/cellphone-link`, `devices/tablet-cellphone`, `devices/smartwatch-list`, `devices/smartwatch-dots`, `devices/input-touchscreen-add`, `devices/foldable-open`, `devices/cellphone-landscape`, `devices/cellphone-landscape-reverse`, `devices/cellphone-portrait-reverse`, `devices/car-run`, `devices/monitors`, `devices/rotary-controller`, `devices/dram-down`, `devices/dram-raindrop`, `devices/dram-cup`, `status/level-empty`, `devices/cellphone-refresh`, `devices/cellphone-gear`, `devices/laptop-resize`, `devices/cellphone-resize`, `devices/tablet-resize`, `devices/foldable-resize`, `devices/smartwatch-1`, `devices/smartwatch-2`, `devices/smartwatch-hand`, `devices/smartwatch-rotate`, `devices/glasses-hand`, `devices/glasses-camera`, `devices/car-monitor`, `devices/laptop-monitor`, `devices/video-television-monitor`, `devices/smartwatch-monitor`, `devices/glasses-monitor`, `devices/vr-headset`, `devices/vr-headset-monitor`, `devices/laptop-cloud`, `devices/foldable-half-folded`, `devices/foldable-flipped`, `devices/foldable-dual-display`, `devices/foldable-rear-display`, `devices/foldable-tent`, `devices/car-cloud`, `devices/cellphone-cloud`, `devices/video-television-cloud`, `devices/smartwatch-cloud`, `devices/auth-sim-globe`, `devices/glasses`, `mimetypes/document-cube`, `devices/cpu-bug`, `devices/cellphone-android`, `devices/cellphone-off`, `devices/monitor-cellphone`, `devices/camera-photo-cancel`, `devices/camera-photo-check`, `devices/camera-photo-hourglass`, `devices/camera-photo-question`, `devices/camera-photo-star`, `devices/camera-photo-gear`, `devices/camera-photo-run`, `devices/camera-photo-pause`, `devices/dram-eye`, `devices/movie-camera-blue`, `devices/movie-camera-red`, `devices/movie-camera-red-cut`, `devices/cpu-particles-blue`, `devices/cpu-particles-red`, `mimetypes/image-compressed`, `mimetypes/cube-compressed`, `mimetypes/file-broken`, `mimetypes/file-dead`, `places/folder-tree`, `places/folder-tree-eye`, `mimetypes/shader-blocks-file`, `mimetypes/shader-file-down`, `mimetypes/shader-include-file`, `mimetypes/shader-rainbow-file`, `devices/monitor-play`, `devices/network-wireless-hotspot-add`, `devices/network-wireless-hotspot-sync`, `devices/game-pad-buttons`, `devices/game-pad-cross`, `devices/phone-apple-iphone-wireless`, `devices/cellphone-drag`, `devices/cellphone-touch`, `devices/game-pad-press`, `devices/joystick-move`, `devices/mouse-move`, `devices/phone-apple-iphone-plug`, `devices/touchpad-magnify`, `devices/touchpad-pan`, `devices/movie-camera-star-grey`, `devices/movie-camera-star-blue`, `devices/movie-camera-star-yellow`, `devices/movie-camera-star-violet`, `mimetypes/text-refresh`, `mimetypes/script-function`, `mimetypes/document-star`, `mimetypes/document-error`, `mimetypes/document-warning`, `mimetypes/document-console`, `mimetypes/document-output`, `places/folder-orange-add` and `places/folder-project`, the `discord` and `claude-desktop` app icons, the modified `network-mobile-0-edge` pair and the re-rendered `view-hidden` and `view-visible` were made with AI (Claude Code, Claude Opus 5.6 / claude-opus-5-6) from existing Luna artwork (the two app icons from the apps' own logos; about 15 of the `places` icons have a newly drawn object or logo); the `weather-clouds-wind` master was created with LM Studio Bionic (Muse Glimmer 1.5 / meta/muse-glimmer-1.5, Q4_K); all other icons and theme assets are human-made.

> **Pending manual review:** the AI-made icons logged on 2026-12-25 (`user-*`, `view-hidden`/`view-visible`, `network-*`, `battery-*`, the other status icons, the `applets` icons, `discord` and `claude-desktop`, the `devices` icons, the `preferences` icons, the `places` icons and `applications-education-science`, the `actions/mail-*` icons, the `actions` icons of batches D03 to D10 and D21 to D39, the `mimetypes` icons of batches D11 to D14, the `apps` icons of batches D15 to D18) and the 2065 icons for intellij-luna-theme logged on 2026-12-27 to 2026-12-29 (batches D01 to D119 and D121 to D156 of that repository) have only been checked by the AI agent and its scripts. The maintainer (klapeto) still needs to review them by hand and edit whatever needs editing.

Every use of AI is listed in [AI-DISCLOSURE.md](AI-DISCLOSURE.md), and every AI-made or AI-modified icon is logged in [instructions/ai-icon-log.md](instructions/ai-icon-log.md).

# Attributions
 - Multiple assets were derived/modified from the [Expose](https://www.opencode.net/phob1an/expose) theme from Phob1an
 - Decorations were derived/modified from [XBoomer](https://github.com/efskap/XBoomer) from efskap

 # License
GPLv3 to respect freedom and the license of the ones derived
