# Ultramarine Niri → Noctalia Setup

An Ultramarine Niri install reworked into a complete Noctalia desktop for Fedora: **Umbriel** (compositor) + **Noctalia** (shell) + **Luciole** (file manager). GNOME-inspired UX (stacking, decorated windows, familiar shortcuts) with the Noctalia palette. This repo (`dotfiles-umbriel`) is managed with GNU Stow.

> New here? Install below, then read the [Guide](GUIDE.md) for keybinds, gestures, customization, and troubleshooting.

## What's Included

- `.config/umbriel/config.toml` — Umbriel compositor config (stacking layout, title bars, blur/shadow, keybinds, window/layer rules).
- `.config/umbriel/machines/local.toml.example` — per-machine output template (copy to `local.toml`, gitignored).
- `.config/noctalia/config.toml` — Noctalia shell config (bar, launcher, dock, window switcher, templates/theming). GUI-managed overrides live in `~/.local/state/noctalia/settings.toml` and win over this file.
- `.config/noctalia/scripts/keybinds.py` — generates the launcher `/help` rows live from the Umbriel config.
- `.config/luciole/config.toml` — Luciole preferences (colors come from Noctalia's generated template).

## Install

1. Install packages:

   ```sh
   sudo dnf install -y umbriel luciole xdg-desktop-portal-umbriel git stow
   ```

   On the Ultramarine Niri image Noctalia, greetd, Alacritty, Firefox and Nautilus are already installed and the Terra repo is preconfigured. On stock Fedora, first add Terra (`sudo dnf install --nogpgcheck --repofrompath 'terra,https://repos.fyralabs.com/terra$releasever' terra-release`) and install Noctalia per its upstream instructions.

2. Clone and stow:

   ```sh
   git clone https://github.com/ashik-maybe/dotfiles-umbriel.git ~/dotfiles-umbriel
   cd ~/dotfiles-umbriel
   mkdir -p ~/Pictures/Screenshots
   stow -n -v .
   stow .
   ```

   If stow reports a conflict (Ultramarine ships a real `~/.config/noctalia/config.toml`), back the stock file up first, e.g. `mv ~/.config/noctalia/config.toml ~/.config/noctalia/config.toml.bak`, then stow. Afterwards log out and select the **Umbriel** session at the greeter.

3. Fonts and cursor come from your system settings — no assets are
   vendored. For the Inter look, install it from your distro
   (e.g. `sudo dnf install rsms-inter-fonts` on Fedora) and pick it
   in your system settings; the configs here follow the system font
   (`font_family = ""`, cursor theme `""`, size 32).

## GNOME-ish, not GNOME

Familiar by design: stacking windows with click-to-focus, decorated
title bars, a flat top bar (32px, bold), Super-key overview and
search, and an activities-style overview. Deliberately beyond
GNOME: instant per-workspace layout switching (stacking ↔ scrolling
↔ dwindle ↔ master), named scratchpads that spawn apps on demand,
quarter-dropzones, a window spread overview, and Noctalia's panels,
dock and widgets. Colours always come from Noctalia's palette —
no GNOME hex values are hardcoded.

If you clone outside `$HOME`, stow with an explicit target:
`stow -t ~ .`

## Validate

```sh
umbriel config validate
noctalia config validate
luciole config validate ~/.config/luciole/config.toml
```

## Updating and Rolling Back

```sh
cd ~/dotfiles-umbriel
git pull && stow -R .   # update
stow -D .               # rollback: removes only the symlinks
```

## Notes and Decisions

- Greeter config is untouched / not managed by this repo.
- No caffeine toggle is configured (no bar widget, control-center shortcut, OSD override, or keybind).
- The Noctalia palette remains its built-in default (no palette file is shipped).
