# Umbriel + Noctalia Workstation

[![Fedora](https://img.shields.io/badge/Fedora-Workstation-blue)](https://fedoraproject.org/)
[![Umbriel](https://img.shields.io/badge/Umbriel-1.0.0-informational)](https://docs.noctalia.dev/umbriel/)
[![Noctalia](https://img.shields.io/badge/Noctalia-v5.7.0-informational)](https://docs.noctalia.dev/noctalia/)
[![Luciole](https://img.shields.io/badge/Luciole-1.1.0-informational)](https://docs.noctalia.dev/luciole/)

Dotfiles for an Umbriel + Noctalia desktop (with the Luciole file
manager) plus the portable CLI stack — fish, terminals, editors,
multiplexers, viewers — on Fedora Workstation, deployed with GNU Stow.
Stacking-first, mouse-first, and lean: the tracked files are the whole
setup, with no hardcoded colours, outputs, or device specifics. Every
app's colours are rendered by Noctalia from the active palette.

## Machine-readable summary

```text
repo:      https://github.com/ashik-maybe/dotfiles-umbriel.git
deploy:    clone to ~/dotfiles-umbriel, then `stow .` from inside it
versions:  umbriel 1.0.0, noctalia v5.7.0, luciole 1.1.0 (Terra)
validate:  umbriel config validate
           noctalia config validate ~/.config/noctalia/config.toml
           luciole config validate ~/.config/luciole/config.toml
shell:     fish (login shell) + Noctalia (bar, launcher, notifications, lock screen)
themes:    Noctalia templates render every app's colour scheme (gitignored outputs)
```

## Installation

```sh
sudo dnf install --nogpgcheck --repofrompath 'terra,https://repos.fyralabs.com/terra$releasever' terra-release terra-gpg-keys
sudo dnf install luciole noctalia umbriel
sudo dnf install -y xdg-desktop-portal-umbriel git stow fish
chsh -s "$(command -v fish)"
git clone https://github.com/ashik-maybe/dotfiles-umbriel.git ~/dotfiles-umbriel
cd ~/dotfiles-umbriel
stow -n -v .   # dry run
stow .
fc-cache -f    # pick up the bundled JetBrains Mono Nerd Font
```

On Ultramarine, Terra is preconfigured and Noctalia is preinstalled;
skip the Terra command and install the remaining packages as above.
Log out and select the **Umbriel** session at your existing display
manager — this repo configures no greeter (`noctalia-greeter` is
optional). If stow reports conflicts, move the reported stock files
aside (e.g. to `*.stock-bak`) and stow again.

Optional tools whose configs are included (install what you use):
`alacritty`, `foot`, `ghostty`, `kitty`, `wezterm`, `tmux`, `zellij`,
`zed`, `vscodium`, `helix`, `lazygit`, `btop`, `bottom`, `bat`, `fzf`,
`mpv`, `sioyek`, `zathura`. VSCodium needs the `noctalia.noctaliatheme`
extension installed once from the marketplace; the Noctalia template
writes its theme file. Community templates are fetched from
`api.noctalia.dev` on first enable, so first login needs network.
`slides-to-pdf` (Luciole) needs `libreoffice-core`.

## Configuration

| File | Purpose |
|---|---|
| `.config/umbriel/config.toml` | Compositor: layouts, keybinds, input, appearance |
| `.config/noctalia/config.toml` | Shell: bar, launcher, taskbar, theme, wallpaper, template IDs |
| `.config/noctalia/templates.toml` | User templates (fish, lazygit, sioyek, mpv) |
| `.config/noctalia/templates/` | Template sources rendered with the active palette |
| `.config/noctalia/hooks/battery-threshold.sh` | Battery-low warning hook (`[hooks]`) |
| `.config/umbriel/scripts/adaptive-scale.py` | Login-time DPI-based display scaling (autostart) |
| `.config/noctalia/scripts/keybinds.py` | Generates the `/help` keybind list from the live config |
| `.config/luciole/config.toml` | File manager preferences |
| `.local/share/luciole/scripts/` | Right-click context scripts for Luciole |
| `.config/fish/`, `.fonts/` | Login shell, abbreviations/functions, JetBrains Mono Nerd Font |
| `.config/{alacritty,foot,ghostty,kitty,wezterm}/` | Terminals — each includes its Noctalia-rendered theme |
| `.config/{tmux,zellij,lazygit}/` | Multiplexers / git TUI — Noctalia-themed |
| `.config/{helix,zed,VSCodium}/` | Editors — Noctalia-themed |
| `.config/{mpv,sioyek,zathura,bat,bottom}/` | Media, PDF, pager and system-monitor configs |

Notes:

- Colours come from Noctalia's palette templates, which render into
  Umbriel, Luciole, terminals, tmux/zellij, editors and viewers. No
  colour values are hardcoded in this repo; generated theme files are
  gitignored. Re-render at any time with `noctalia msg templates-apply`
  (Noctalia also applies them on theme changes).
- Custom user templates cover fish prompt colours, lazygit, sioyek and
  mpv subtitle colours; their sources live under
  `.config/noctalia/templates/` and outputs are generated at runtime.
- Per-machine output/input values belong in
  `.config/umbriel/machines/local.toml` (gitignored; see the
  `.example` beside it), never in the tracked base config.
- Display scaling is adaptive at login: `adaptive-scale.py` reads
  each output's DPI (`umbriel outputs --json`) and applies a
  GNOME-style scale bucket at runtime. Opt out with
  `UMBRIEL_NO_ADAPTIVE=1`; re-run it after config-changing reloads
  or monitor hotplug (`python3 -B ~/.config/umbriel/scripts/adaptive-scale.py`).
- Keybind help: searchable Noctalia launcher `/help` (opened by `Mod+/` / `Mod+Shift+/`), generated by `.config/noctalia/scripts/keybinds.py` (grouped/humanized/deduped); the native Umbriel cheatsheet is unbound. Keybindings follow Ultramarine Niri defaults mapped to Umbriel (`Mod+T` opens Alacritty, `Mod+B` Firefox, `Mod+E` Luciole, `Alt+Tab` cycles windows natively). Scratchpads pick the first installed of `$TERMINAL`, foot, alacritty, kitty, gnome-terminal, ghostty.
- Adaptive UI/popups (logical px; compositor output scale from `adaptive-scale.py`): Noctalia launcher width `clamp(560, 0.5*logical_width, 1100)` (760 @1536 logical), control center `0.42*logical_width` (~640), notifications/OSD top-center `offset_y = 16` (opposite bottom bar), Umbriel overview zoom `clamp(900/logical_width, 0.5, 0.75)` (~0.6), Noctalia settings fractional `0.66x0.85`, scratchpads proportional, cursor 24 logical. Other UI sizes remain logical px and scale with output scale 1.25.
- Bottom bar stays at bottom to keep the top-left overview hot corner clear.
- Custom button widgets use `[widget.<name>.actions] left = ...` gesture bindings.
- GUI settings override these files (`settings.toml` in state dirs for Noctalia, beside the config for Luciole). Put durable settings in the tracked files.

<details>
<summary><strong>Guide for new users</strong></summary>

### First login

Select **Umbriel** at your display manager. You should see the top
bar and a wallpaper — nothing else is required.

### Finding things

- **Apps:** click the search icon at the top-left, or press
  `Mod+Space`. Move the pointer to the top-left corner (or press
  `Mod+O`) for the overview, then click where you want to go.
- **Windows:** running apps live in the center of the top bar —
  left-click focuses or launches, middle-click closes. The focused
  window carries the colored outline.
- **Workspaces:** click a numbered pill at the top-left of the bar,
  press `Mod+1`–`9`, scroll on an empty stretch of bar, or swipe
  three fingers.
- **Scratchpads:** the icons at the far left toggle terminal, files,
  and monitor pockets; the camera icon takes a screenshot.
  `Mod+E` opens Luciole, and `Mod+/` (or `Mod+Shift+/`) opens the
  searchable keybind list generated from your live config. The
  launcher also understands `/term`, `/files`, `/shot`, `/lock`,
  and `/ssh`.

### Arranging windows

- Ultramarine Niri defaults apply: `Mod+arrows`/`HJKL` focus,
  `Mod+Ctrl+arrows` moves columns/windows, `Mod+R` cycles column
  widths, `Mod+F` maximizes the column, `Mod+M` maximizes to edges,
  `Mod+Shift+F` fullscreens, and `Mod+W` toggles column tabs.
- The default layout is stacking (free windows + snap zones);
  workspace layouts stay configurable in `umbriel/config.toml` and
  the Noctalia controls.

### Tweaking safely

Edit the tracked file (it is a symlink into this clone), change one
thing at a time, save, then run the matching validate command under
Verification (changes apply live; a bad edit keeps the last working
config). Settings made in the Noctalia/Luciole GUIs are stored
separately and **win over** these files — if a change here seems
ignored, that file is why; put durable settings in the tracked files.

</details>

## Verification

```sh
umbriel config validate
noctalia config validate ~/.config/noctalia/config.toml
luciole config validate ~/.config/luciole/config.toml
fish -n ~/.config/fish/config.fish
noctalia msg templates-apply   # regenerate every app theme
```

Expected: validation passes and every generated theme file exists (see
`.gitignore` for the full list). Skip any component you have not
installed.

## Updating and uninstalling

```sh
cd ~/dotfiles-umbriel && git pull   # update; stowed files follow the clone
stow -D .                           # remove the symlinks from $HOME
```

## Documentation

- [Umbriel](https://docs.noctalia.dev/umbriel/) — compositor configuration
- [Noctalia](https://docs.noctalia.dev/noctalia/) — shell configuration and theming
- [Luciole](https://docs.noctalia.dev/luciole/) — file manager configuration

## License

No license is granted. These are personal configurations shared for
reference.
