# Ultramarine Niri → Noctalia Setup

An Ultramarine Niri install reworked into a complete Noctalia desktop for Fedora: **Umbriel** (compositor) + **Noctalia** (shell) + **Luciole** (file manager). GNOME-inspired UX (stacking, decorated windows, familiar shortcuts) with the Noctalia palette. This repo (`dotfiles-umbriel`) is managed with GNU Stow.

> New here? Install below, then read the [Guide](GUIDE.md) for keybinds, gestures, customization, and troubleshooting.

## What's Included

- `.config/umbriel/config.toml` — Umbriel compositor config (stacking layout, title bars, blur/shadow, Posy cursor, keybinds, window/layer rules).
- `.config/umbriel/machines/local.toml.example` — per-machine output template (copy to `local.toml`, gitignored).
- `.config/noctalia/config.toml` — Noctalia shell config (bar, launcher, dock, window switcher, templates/theming). GUI-managed overrides live in `~/.local/state/noctalia/settings.toml` and win over this file.
- `.config/noctalia/scripts/keybinds.py` — generates the launcher `/help` rows live from the Umbriel config.
- `.config/luciole/config.toml` — Luciole preferences (colors come from Noctalia's generated template).
- `.config/fontconfig/conf.d/10-nerd-font-symbols.conf` — trimmed alias preferring Symbols Nerd Font for `monospace`/`Inter`.
- `.fonts/Inter/` — Inter font files (vendored).
- `.fonts/NerdFontsSymbolsOnly/` — Nerd Font symbols-only TTFs (vendored).
- `.icons/Posy_Cursor/` — Posy cursor theme (vendored; directory name is case-sensitive: `Posy_Cursor`).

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

3. Fonts and cursor:

   ```sh
   fc-cache -f ~/.fonts
   gsettings set org.gnome.desktop.interface font-name 'Inter 11'
   gsettings set org.gnome.desktop.interface cursor-theme 'Posy_Cursor'
   gsettings set org.gnome.desktop.interface cursor-size 32
   ```

   The Posy cursor is vendored in `.icons/Posy_Cursor/` and selected by the Umbriel config (`Posy_Cursor`, size 32).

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
