# Umbriel + Noctalia Workstation

[![Fedora](https://img.shields.io/badge/Fedora-Workstation-blue)](https://fedoraproject.org/)
[![Umbriel](https://img.shields.io/badge/Umbriel-1.0.0-informational)](https://docs.noctalia.dev/umbriel/)
[![Noctalia](https://img.shields.io/badge/Noctalia-v5.7.0-informational)](https://docs.noctalia.dev/noctalia/)
[![Luciole](https://img.shields.io/badge/Luciole-1.1.0-informational)](https://docs.noctalia.dev/luciole/)

Dotfiles for an Umbriel + Noctalia desktop on Fedora Workstation,
deployed with GNU Stow.

## Install

Enable Terra, then install Umbriel, Noctalia, and Luciole:

```sh
sudo dnf install --nogpgcheck --repofrompath 'terra,https://repos.fyralabs.com/terra$releasever' terra-release terra-gpg-keys
sudo dnf install luciole noctalia umbriel
sudo dnf install -y xdg-desktop-portal-umbriel git stow
```

Clone and stow:

```sh
git clone https://github.com/ashik-maybe/dotfiles-umbriel.git ~/dotfiles-umbriel
cd ~/dotfiles-umbriel
stow -n -v .   # dry run
stow .
```

If stow reports conflicts, move the reported stock files aside first
(e.g. to `*.stock-bak`), then stow again. Log out and select the
**Umbriel** session at your existing display manager. (No greeter
configuration is included; `noctalia-greeter` is optional.)

On Ultramarine, Terra is preconfigured and Noctalia is preinstalled;
skip the first command and install the remaining packages as above.

## Configuration

| File | Purpose |
|---|---|
| `.config/umbriel/config.toml` | Compositor: layouts, keybinds, input, appearance |
| `.config/noctalia/config.toml` | Shell: bar, launcher, taskbar, theme, wallpaper |
| `.config/luciole/config.toml` | File manager preferences |

Notes:

- Colours come from Noctalia's palette templates, which render into
  Umbriel and Luciole. No colour values are hardcoded in this repo.
- GUI settings override these files (`settings.toml` in state dirs
  for Noctalia, beside the config for Luciole). Put durable settings
  in the tracked files.
- Layouts: every workspace uses scrolling by default. `Mod+Shift+T`
  toggles stacking/scrolling on the current workspace;
  `Mod+Alt+1..4` selects stacking, scrolling, dwindle, or master.
- Scratchpads: terminal (`Mod+grave`), monitor (`Mod+Shift+grave`),
  files (`Mod+Ctrl+grave`).

<details>
<summary><strong>Guide for new users</strong></summary>

### First login

Select **Umbriel** at your display manager. You should see a top bar,
a wallpaper, and any already-open windows. Nothing else is required.

### Opening and finding things

- **Launcher:** click the search icon at the top-left, or press
  `Mod+Space`. Type to search applications. Type `/help` for a
  searchable list of keybinds generated from the live config.
- **Overview:** `Mod+O`, four-finger swipe up, or rest the pointer
  in the top-left corner for half a second. Click a window or
  workspace to jump to it. `Mod+Shift+O` opens the window spread.
- **Running apps:** in the center of the top bar. Left-click focuses
  or launches, middle-click closes, scroll cycles windows.
- **Workspaces:** `Mod+1`–`9`, `Mod+wheel`, or three-finger swipe
  up/down. Click a workspace pill in the top bar to switch.

### Windows

- Click to focus. Drag a title bar (or `Mod`+left-drag) to move a window.
- Drag window edges or corners to resize; `Mod`+right-drag also resizes.
- Double-click a title bar to maximize/restore.
- `Mod+Q` closes the focused window. The close button is on the right
  end of every title bar.
- `Mod+V` toggles floating; `Mod+Shift+T` switches this workspace
  between scrolling columns and free stacking windows.

### Touchpad gestures

- Three-finger swipe up/down: previous/next workspace
- Three-finger swipe left/right: pan the column strip
- Four-finger swipe up/left: overview; down/right: window spread

### Changing settings

Edit the tracked files in `~/.config/...` — they are symlinks into
this clone, so edits here are the repo edits. Save (changes apply
live), then run the matching validate command below. Settings made
in the Noctalia GUI are stored separately and override these files;
move durable settings into the tracked files.

### If something looks wrong

- **Config error:** a panel shows the file and line; the validate
  commands below print the same diagnostics.
- **Setting ignored:** check the GUI settings file mentioned above.
- **Black screen in a VM:** enable 3D acceleration in the VM display settings.

</details>

## Verification

```sh
umbriel config validate
noctalia config validate ~/.config/noctalia/config.toml
luciole config validate ~/.config/luciole/config.toml
```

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
