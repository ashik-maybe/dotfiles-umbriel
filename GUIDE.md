# Guide

Ultramarine-based Noctalia desktop stack for Fedora: **Umbriel** (compositor) + **Noctalia** (shell) + **Luciole** (file manager). GNOME-inspired UX (stacking, decorated windows, familiar shortcuts) with the Noctalia palette.

> Installing first? Follow [README.md](README.md), then come back here.

## Contents

- [Stack](#stack)
- [Config Layering](#config-layering)
- [Keybinds](#keybinds)
- [Gestures](#gestures)
- [Layout and Windows](#layout-and-windows)
- [Bar, Launcher, Dock](#bar-launcher-dock)
- [Theming](#theming)
- [Help Surfaces](#help-surfaces)
- [Design Tokens and Resources](#design-tokens-and-resources)
- [Troubleshooting](#troubleshooting)

## Stack

- **Umbriel** — Wayland compositor (stacking layout, decorations, blur/shadow).
- **Noctalia** — shell (bar, launcher, dock, control center, notifications, window switcher).
- **Luciole** — file manager.

## Config Layering

### Umbriel

- Base (tracked): `~/.config/umbriel/config.toml`
- Optional includes (from the base): `noctalia.toml` and `machines/local.toml` (both optional).
- Per-machine outputs: copy `.config/umbriel/machines/local.toml.example` to `~/.config/umbriel/machines/local.toml` (gitignored) and define outputs there. Keep resolutions/positions/scales out of the tracked base config. Noctalia per-monitor bar/dock overrides likewise live in GUI-managed state settings, not the tracked base.

Example `machines/local.toml`:

```toml
[output."DP-1"]
mode = "highest_resolution"
scale = 1.0
position = [0, 0]

[output."HDMI-A-1"]
enabled = false
```

### Noctalia

- Base (tracked): `~/.config/noctalia/config.toml`
- GUI-managed state (wins over base): `~/.local/state/noctalia/settings.toml`

If a setting seems ignored, check the GUI state file — it takes precedence.

### Luciole

- Preferences: `~/.config/luciole/config.toml`
- GUI overrides (win over base): `~/.config/luciole/settings.toml`
- Colors are supplied by Noctalia's generated `colors.toml` template (not hand-edited here).

### Fonts and Cursor

- Fonts follow the system configuration (`font_family = ""` in Noctalia,
  `font = "sans 10"` in Umbriel title bars). For Inter specifically,
  install it from your distro (e.g. `rsms-inter-fonts` on Fedora) and
  select it in system settings / `fontconfig`.
- Cursor theme also follows the system (`theme = ""`, size 32); GTK apps
  read the same XCURSOR settings via the session environment.

## Keybinds

`Mod` is `Super` (see `mod_key` in the Umbriel config). Keybinds are accelerators, not requirements — every action below is also reachable by mouse or touchpad (see [Gestures](#gestures) and [Bar, Launcher, Dock](#bar-launcher-dock)).

| Key | Action |
| --- | --- |
| `Mod+Space` | Launcher (Noctalia) |
| `Mod+O` | Overview toggle |
| Top-left hot corner | Open overview (500 ms delay) |
| `Alt+Tab` / `Alt+Shift+Tab` | Window switcher (hold / reverse) |
| `Mod+Return` | Terminal (Alacritty) |
| `Mod+E` | File manager (Luciole) |
| `Mod+B` | Browser (Firefox) |
| `Alt+F4` | Close window |
| `Mod+F` | Toggle fullscreen |
| `Mod+M` | Toggle maximize-to-edges |
| `Mod+Up` / `Mod+Down` | Maximize / restore window |
| `Mod+Shift+D` | Toggle dock |
| `Mod+H` / `Mod+J` / `Mod+K` / `Mod+L` | Focus window left / down / up / right |
| `Mod+Left` / `Mod+Right` | Snap window to left / right half |
| `Mod+Ctrl+Up` / `Mod+Ctrl+Down` | Snap window to top / bottom half |
| `Mod+Ctrl+Home` / `Page_Up` / `End` / `Page_Down` | Snap window to a corner |
| `Mod+Ctrl+R` | Restore window size/position |
| `Mod+Shift+M` / `Mod+Shift+R` | Minimize / restore window |
| `Mod+D` | Show desktop / restore windows |
| `Mod+P` | Pin window above others |
| `Mod+grave` | Dropdown terminal scratchpad (Alacritty) |
| `Mod+R` | Enter resize mode (see [Design Tokens and Resources](#design-tokens-and-resources)) |
| `Mod+1`–`Mod+8`, `Mod+End` | Switch workspace 1–8 / last (9) |
| `Ctrl+Alt+Left` / `Right`, `Ctrl+Alt+Up` / `Down` | Previous/next workspace (horizontal / vertical) |
| `Mod+Page_Up` / `Mod+Page_Down` | Previous/next workspace |
| `Mod+WheelUp` / `Mod+WheelDown` | Previous/next workspace (150 ms cooldown) |
| `Mod+Shift+Page_Up` / `Page_Down`, `Mod+Shift+1`–`Mod+Shift+8`, `Mod+Shift+End` | Move window to another workspace / last |
| `Mod+Shift+Left` / `Right` | Move window to left / right monitor |
| `Mod+V` | Notifications panel |
| `Mod+Shift+V` | Clipboard panel |
| `Mod+Shift+Slash` | Searchable keybind help (see [Help Surfaces](#help-surfaces)) |
| `Mod+Ctrl+Slash` | Raw native cheatsheet (fallback) |
| `Mod+Shift+Space` | Next keyboard layout |
| `Alt+Escape` / `Alt+Shift+Escape` | Focus next / previous window |
| `Mod+MouseMiddle` | Toggle fullscreen |
| `Mod+MouseBack` / `Mod+MouseForward` | Focus previous / next window |
| `Print` / `Alt+Print` / `Shift+Print` | Screenshot region / window / screen |
| `Ctrl+Alt+L` | Lock screen |
| `Ctrl+Alt+Delete` | Session menu (log out, restart, shut down) |
| `Mod+Shift+Escape` | Toggle shortcut passthrough (VMs/games) |
| `XF86AudioRaiseVolume` / `XF86AudioLowerVolume` / `XF86AudioMute` / `XF86AudioMicMute` | Volume up / down / mute / mic mute |
| `XF86AudioPlay` / `Next` / `Prev`, `XF86MonBrightnessUp` / `Down` | Media play-pause/next/previous, brightness |

## Gestures

GNOME-style map (Umbriel `workspaces` swipes follow your fingers and the workspace axis, which defaults to vertical — see `machines/local.toml.example` to flip it per output):

| Gesture | Action |
| --- | --- |
| 3-finger swipe up/down | Previous/next workspace |
| 3-finger swipe left/right | Pan the workspace strip (scrolling layout) / filmstrip inside the overview; on the stacking desktop use vertical swipes, `Ctrl+Alt+←/→`, or the workspace pills |
| 4-finger swipe up | Open overview |
| 4-finger swipe down | Close overview (opposite swipe) |
| 4-finger swipe left/right | Window spread (all windows on all workspaces) |

Limitations (compositor has no such tokens): there is no pinch gesture and no touchscreen edge-swipe. Nearest equivalents are the top-left hot corner (overview) and top-right hot corner (control center). Mouse wheel over the bar's empty areas also switches workspaces (dead-zone scroll).

## Layout and Windows

- **Stacking** layout with decorated windows (negotiated title bar: minimize/maximize/close; CSD apps draw their own headerbar).
- **Drop zones** enabled: dragging to edges/corners snaps/maximizes/regions (top = maximize, corners/edges = region).
- Extent presets: 1/3, 1/2, 2/3.
- Window rules: Noctalia app floats at a default size; picture-in-picture floats bottom-right; Firefox uses windowed fullscreen; dialogs float with a close button; GNOME Text Editor uses no border/shadow/title bar.
- Layer rules: blur only on the Noctalia dock layer; all other Noctalia layers have blur off.

## Bar, Launcher, Dock

- Top bar, solid, capsule off, Inter font, clock centered, search + workspace pills left, tray/network/bluetooth/volume/battery/notifications/control center (owl) right.
- Launcher: floating, centered, full layout with app grid.
- Dock: left, smart auto-hide (visible when the workspace is empty), 48px icons, pinned `firefox`, `luciole`, `alacritty`, grid-dots launcher button at the end, running dots on.
- Responsive per-monitor overrides (examples in config): `Virtual-1` (smaller bar/margins/font, dock bottom 40px, trimmed bar end widgets) and `eDP-1` (laptop-tuned bar).

## Theming

- Theme mode `dark`, `sync_color_scheme = true`.
- Built-in templates enabled: `alacritty`, `btop`, `umbriel`, `luciole`.
- Community templates enabled: `pywalfox` (install the Pywalfox Firefox extension once, then restart Firefox).
- Wallpaper directory: `/usr/share/backgrounds`. Backdrop disabled.
- Palette is Noctalia's built-in default (no palette file shipped).

## Help Surfaces

One source of truth: the Umbriel config.

- `Super+Shift+/` — searchable help: opens the launcher prefilled with `/help` (friendly descriptions generated live from `~/.config/umbriel/config.toml` by `~/.config/noctalia/scripts/keybinds.py`; fits and scrolls at any screen size). Click a row to copy it.
- `Super+Ctrl+/` — native Umbriel cheatsheet: raw live dump fallback (accurate and palette-matched, but ungrouped and keyboard-only and can overflow small screens; any key closes it and still runs).
- The old Ultramarine `kenn/keybind-cheatsheet` plugin is intentionally NOT used: it only parses Niri configs and would show stale binds under Umbriel. `[plugins] enabled = []` pins this.

## Design Tokens and Resources

- **Tokens**: corner radius `15` (surfaces) / `8` (inset) / `0` (bar); spacing base `8` (`gap = 8`, bar padding/spacing aligned). Motion: `250 ms` / `easeout` default with spring curves for windows/workspaces/overview/border (`spring:1,900` / `1,800` / `1,1000`); window drag physics off. Elevation: windows shadowed (softness 12, no border), shell bar/panels/dock flat (popup shadows off); type follows the system font (title bars `sans 10`); palette is Noctalia's built-in default — no colours are hardcoded in this repo.
- **Hot corners**: top-left → overview (`overview-open`, 500 ms). Top-right → control center (`noctalia msg panel-toggle control-center`, 500 ms). Bottom corners disabled. Note: corners are inactive while the focused window on that output is fullscreen.
- **Resize submap**: `Mod+R` enters resize mode. `H`/`J`/`K`/`L` or arrows resize by `±0.02` (fine, hold to repeat); `Shift+H`/`J`/`K`/`L` by `±0.1` (coarse). `Escape` or `Return` exits (resets submap).
- **Idle timers**: lock after 600 s, screen off after 660 s (pinned in `[idle]`; lock-and-suspend is defined at 900 s but disabled).
- **Background polling**: system monitor at 15 s CPU/memory/network, GPU group off, disk 30 s; calendar refresh 60 min; launcher currency-rate fetching off; plugin auto-update off.
- **Resources / reduced motion**: blur is enabled only on the dock layer (`^noctalia-dock$`); other Noctalia layers have blur off. Window switcher uses compact style. Wallpaper and lockscreen use fade transitions. For reduced motion, set `[animation].enabled = false` (Umbriel) and `[shell.animation].enabled = false` (Noctalia).
- **Validation**: `umbriel config validate` · `noctalia config validate`

## Troubleshooting

- **VM / no 3D acceleration**: expect poor performance or compositor issues; ensure 3D acceleration is enabled in the VM. The `Virtual-1` monitor overrides keep the bar/dock conservative for small VM displays.
- **Config errors**: run `umbriel config validate`, `noctalia config validate`, and `luciole config validate ~/.config/luciole/config.toml`. Fix the reported file/line before restarting.
- **GUI overrides winning**: Noctalia GUI state lives in `~/.local/state/noctalia/settings.toml` and overrides `~/.config/noctalia/config.toml`. Edit or remove the conflicting key in the state file if a base-config change appears ignored.
- **Cursor/icons not applied**: re-run `fc-cache -f ~/.fonts` and confirm `~/.icons/Posy_Cursor/` exists; Umbriel also exports `XCURSOR_THEME`/`XCURSOR_SIZE`.
- **Cursor case**: the theme directory must be named exactly `Posy_Cursor` (case-sensitive). A `Posy's-improved-cursors` folder will not match the `Posy_Cursor` setting.
- **Recent-files warning**: a `gvfsd-recent` "recently-used.xbel" missing-file warning is expected while Luciole's `remember_recent = false` is set; it is harmless.
- **Per-machine display issues**: put output mode/scale/position in `~/.config/umbriel/machines/local.toml` (not the tracked base config).
- **Lean system tweaks (optional, low-end machines)**: `systemctl --user mask gvfsd-wsdd.service gvfsd-dnssd.service` stops Windows-network discovery sidecars (~37 MB PSS) if you never browse network places; truncate `~/.cache/noctalia/noctalia.log` occasionally (it grows unbounded); set `QT_QPA_PLATFORMTHEME=qt6ct` in the Umbriel `[environment]` only on machines with qt6ct installed.
