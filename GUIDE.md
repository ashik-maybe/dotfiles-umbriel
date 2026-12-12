# Guide

## Stack

- **Umbriel** — Wayland compositor (stacking layout, decorations, blur/shadow).
- **Noctalia** — shell (bar, launcher, dock, control center, notifications, window switcher).
- **Luciole** — file manager.

UX is GNOME-inspired (stacking + decorated windows, familiar shortcuts) while keeping the Noctalia palette/look.

## Config layering

### Umbriel

- Base (tracked): `~/.config/umbriel/config.toml`
- Optional includes (from the base): `noctalia.toml` and `machines/local.toml` (both optional).
- Per-machine outputs: copy `.config/umbriel/machines/local.toml.example` to `~/.config/umbriel/machines/local.toml` (gitignored) and define outputs there. Keep resolutions/positions/scales out of the tracked base config.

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
- Colors are supplied by Noctalia's generated `colors.toml` template (not hand-edited here).

## Keybind quick reference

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
| `Mod+Shift+D` | Toggle dock |
| `Mod+H/J/K/L` | Focus window by direction |
| `Mod+Left/Right`, `Mod+Up/Down` | Snap window half / maximize-restore |
| `Mod+1`–`Mod+9`, `Mod+End` | Switch workspace 1–9 / last |
| `Ctrl+Alt+←/→`, `Ctrl+Alt+↑/↓` | Previous/next workspace (horizontal/vertical) |
| `Mod+Shift+M` / `Mod+Shift+R` | Minimize / restore window |
| `Ctrl+Alt+Delete` | Session menu (log out, restart, shut down) |
| Media / brightness keys | Routed to Noctalia (volume/media/brightness) |

`Mod` is `Super` (see `mod_key` in the Umbriel config).

## Layout and windows

- **Stacking** layout with decorated windows (title bar on, minimize/maximize/close buttons).
- **Drop zones** enabled: dragging to edges/corners snaps/maximizes/regions (top = maximize, corners/edges = region).
- Extent presets: 1/3, 1/2, 2/3.
- Window rules: Noctalia app floats at a default size; picture-in-picture floats bottom-right; Firefox uses windowed fullscreen; dialogs float with a close button; GNOME Text Editor uses no border/shadow/title bar.
- Layer rules: blur only on the Noctalia dock layer; all other Noctalia layers have blur off.

## Bar, launcher, dock (Noctalia)

- Top bar, solid, capsule off, Inter font, clock centered, search + workspace pills left, system widgets + control center (owl) right.
- Launcher: floating, centered, full layout with app grid.
- Dock: left, smart auto-hide (visible when the workspace is empty), 48px icons, pinned `firefox`, `luciole`, `alacritty`.
- Responsive per-monitor overrides (examples in config): `Virtual-1` (smaller bar/margins/font, dock bottom 40px, trimmed bar end widgets) and `eDP-1` (laptop-tuned bar).

## Templates / theming

- Theme mode `dark`, `sync_color_scheme = true`.
- Built-in templates enabled: `alacritty`, `btop`, `umbriel`, `luciole`, `qt`.
- Community templates enabled: `pywalfox`, `starship`.
- Wallpaper directory: `/usr/share/backgrounds`. Backdrop disabled.
- Palette is Noctalia's built-in default (no palette file shipped).

## Troubleshooting

- **VM / no 3D acceleration**: expect poor performance or compositor issues; ensure 3D acceleration is enabled in the VM. The `Virtual-1` monitor overrides keep the bar/dock conservative for small VM displays.
- **Config errors**: run `umbriel config validate`, `noctalia config validate`, and `luciole config validate ~/.config/luciole/config.toml`. Fix the reported file/line before restarting.
- **GUI overrides winning**: Noctalia GUI state lives in `~/.local/state/noctalia/settings.toml` and overrides `~/.config/noctalia/config.toml`. Edit or remove the conflicting key in the state file if a base-config change appears ignored.
- **Cursor/icons not applied**: re-run `fc-cache -f ~/.fonts` and confirm `~/.icons/Posy_Cursor/` exists; Umbriel also exports `XCURSOR_THEME`/`XCURSOR_SIZE`.
- **Cursor case**: the theme directory must be named exactly `Posy_Cursor` (case-sensitive). A `Posy's-improved-cursors` folder will not match the `Posy_Cursor` setting.
- **Recent-files warning**: a `gvfsd-recent` "recently-used.xbel" missing-file warning is expected while Luciole's `remember_recent = false` is set; it is harmless.
- **Per-machine display issues**: put output mode/scale/position in `~/.config/umbriel/machines/local.toml` (not the tracked base config).
- **Lean system tweaks (optional, low-end machines)**: `systemctl --user mask gvfsd-wsdd.service gvfsd-dnssd.service` stops Windows-network discovery sidecars (~37 MB PSS) if you never browse network places; truncate `~/.cache/noctalia/noctalia.log` occasionally (it grows unbounded); set `QT_QPA_PLATFORMTHEME=qt6ct` in the Umbriel `[environment]` only on machines with qt6ct installed.

## Cohesion tokens, hot corners and resize mode

- **Tokens**: corner radius `12` (surfaces) / `8` (inset) / `0` (bar); spacing base `8` (`gap = 8`, bar padding/spacing aligned). Motion: `250ms` / `easeout` default with spring curves for windows/workspaces/overview/border (`spring:1,900` / `1,800` / `1,1000`); window drag physics off. Elevation: windows shadowed (softness 4), shell panels/bar flat; palette is Noctalia's built-in default.
- **Hot corners**: top-left → overview (`overview-open`, 500 ms). Top-right → control center (`noctalia msg panel-toggle control-center`, 500 ms). Bottom corners disabled. Note: corners are inactive over fullscreen (`bubble`).
- **Resize submap**: `Mod+R` enters resize mode. `H/J/K/L` or arrows resize by `±0.02` (fine); `Shift+H/J/K/L` by `±0.1` (coarse). `Escape` or `Return` exits (resets submap).
- **Resources / reduced motion**: blur is enabled only on the dock layer (`^noctalia-dock$`); other Noctalia layers have blur off. Window switcher uses compact style. Wallpaper and lockscreen use fade transitions. For reduced motion, set `[animation].enabled = false` (Umbriel) and `[shell.animation].enabled = false` (Noctalia).
- **Validation**: `umbriel config validate` · `noctalia config validate`

## QoL bindings

- `XF86AudioMicMute` mic mute; `Mod+WheelUp/Down` (150 ms cooldown) switch workspaces.
- `Mod+Page_Up/Down` switch workspaces; `Mod+Shift+Page_Up/Down` and `Mod+Shift+1..8` move the window between workspaces; `Ctrl+Alt+←/→/↑/↓` switch workspaces horizontally/vertically.
- `Mod+End` and `Mod+Shift+End` last workspace / move window there.
- `Mod+Shift+V` clipboard panel, `Mod+V` notifications panel.
- `Mod+MouseMiddle` fullscreen, `Mod+MouseBack/Forward` previous/next window.
- `Mod+grave` dropdown terminal scratchpad (Alacritty), `Mod+P` pin window above others.

## Help surfaces (one source: the Umbriel config)

- `Super+Shift+/` — searchable help: opens the launcher prefilled with `/help` (friendly descriptions generated live from `~/.config/umbriel/config.toml` by `~/.config/noctalia/scripts/keybinds.py`; fits and scrolls at any screen size). Click a row to copy it.
- `Super+Ctrl+/` — native Umbriel cheatsheet: raw live dump fallback (accurate and palette-matched, but ungrouped and keyboard-only and can overflow small screens; any key closes it and still runs).
- The old Ultramarine `kenn/keybind-cheatsheet` plugin is intentionally NOT used: it only parses Niri configs and would show stale binds under Umbriel. `[plugins] enabled = []` pins this.

## Gestures (touchpad)

GNOME-style map (Umbriel `workspaces` swipes follow your fingers and the workspace axis, which defaults to vertical — see `machines/local.toml.example` to flip it per output):

| Gesture | Action |
| --- | --- |
| 3-finger swipe up/down | Previous/next workspace |
| 3-finger swipe left/right | Pan the workspace strip (scrolling layout) / filmstrip inside the overview; on the stacking desktop use vertical swipes, `Ctrl+Alt+←/→`, or the workspace pills |
| 4-finger swipe up | Open overview |
| 4-finger swipe down | Close overview (opposite swipe) |
| 4-finger swipe left/right | Window spread (all windows on all workspaces) |

Limitations (compositor has no such tokens): there is no pinch gesture and no touchscreen edge-swipe. Nearest equivalents are the top-left hot corner (overview) and top-right hot corner (control center). Mouse wheel over the bar's empty areas also switches workspaces (dead-zone scroll).
