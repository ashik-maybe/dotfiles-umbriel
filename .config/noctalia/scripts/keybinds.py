#!/usr/bin/env python3
"""Generate grouped keybind help lines from the live Umbriel config.

Reads ~/.config/umbriel/config.toml and prints one ``<chords>\t<description>``
line per unique action for Noctalia's ``/help`` launcher provider. Identical
actions bound to multiple chords are merged into one entry.
"""

import pathlib
import tomllib

CONFIG = pathlib.Path.home() / ".config" / "umbriel" / "config.toml"

CATEGORY_ORDER = [
    "Apps",
    "Shell",
    "Focus",
    "Move",
    "Workspaces",
    "Monitors",
    "Size",
    "Window",
    "Media",
    "Screenshots",
    "Session",
]

KEY_ALIASES = {
    "Semicolon": ";",
    "Comma": ",",
    "Period": ".",
    "Slash": "/",
    "Backslash": "\\",
    "BracketLeft": "[",
    "BracketRight": "]",
    "Minus": "-",
    "Equal": "=",
    "Page_Up": "PgUp",
    "Page_Down": "PgDn",
    "Escape": "Esc",
    "grave": "`",
    "WheelUp": "Wheel↑",
    "WheelDown": "Wheel↓",
    "WheelLeft": "Wheel←",
    "WheelRight": "Wheel→",
}

XF86_HUMAN = {
    "XF86AudioRaiseVolume": "Volume↑",
    "XF86AudioLowerVolume": "Volume↓",
    "XF86AudioMute": "Mute",
    "XF86AudioMicMute": "Mic mute",
    "XF86AudioPlay": "Play/Pause",
    "XF86AudioNext": "Next track",
    "XF86AudioPrev": "Previous track",
    "XF86AudioStop": "Stop",
    "XF86MonBrightnessUp": "Brightness↑",
    "XF86MonBrightnessDown": "Brightness↓",
}

# action -> (category, friendly description)
EXACT = {
    # Apps
    "spawn alacritty": ("Apps", "Open terminal (Alacritty)"),
    "spawn firefox": ("Apps", "Open browser (Firefox)"),
    "spawn luciole": ("Apps", "Open files (Luciole)"),
    # Shell / Noctalia panels
    "spawn noctalia msg panel-toggle launcher": ("Shell", "Open app launcher"),
    "spawn noctalia msg panel-toggle launcher /help": ("Shell", "Keybind help"),
    "spawn noctalia msg panel-toggle control-center": ("Shell", "Open Control Center"),
    "spawn noctalia msg settings-toggle": ("Shell", "Toggle Noctalia settings"),
    "spawn noctalia msg panel-toggle clipboard": ("Shell", "Clipboard history"),
    # Focus
    "window-focus-left": ("Focus", "Focus left"),
    "window-focus-right": ("Focus", "Focus right"),
    "window-focus-up": ("Focus", "Focus up"),
    "window-focus-down": ("Focus", "Focus down"),
    "window-focus-next": ("Focus", "Focus next window"),
    "window-focus-previous": ("Focus", "Focus previous window"),
    "window-focus-switch-floating": ("Focus", "Switch floating / tiled focus"),
    "column-focus-first": ("Focus", "Focus first column"),
    "column-focus-last": ("Focus", "Focus last column"),
    "column-toggle-tabbed": ("Focus", "Toggle tabbed column"),
    "overview-toggle": ("Focus", "Toggle overview"),
    # Move
    "column-center": ("Move", "Center column"),
    "column-move-left": ("Move", "Move column left"),
    "column-move-right": ("Move", "Move column right"),
    "column-move-to-first": ("Move", "Move column to first"),
    "column-move-to-last": ("Move", "Move column to last"),
    "column-move-to-workspace-previous": ("Move", "Move column to previous workspace"),
    "column-move-to-workspace-next": ("Move", "Move column to next workspace"),
    "window-move-up": ("Move", "Move window up in column"),
    "window-move-down": ("Move", "Move window down in column"),
    "window-consume-from-right": ("Move", "Pull next window into column"),
    "window-consume-or-expel-left": ("Move", "Merge / split left column"),
    "window-consume-or-expel-right": ("Move", "Merge / split right column"),
    "window-toggle-floating": ("Move", "Toggle floating"),
    # Workspaces
    "workspace-previous": ("Workspaces", "Previous workspace"),
    "workspace-next": ("Workspaces", "Next workspace"),
    "workspace-move-up": ("Workspaces", "Move workspace up"),
    "workspace-move-down": ("Workspaces", "Move workspace down"),
    # Monitors
    "output-focus-left": ("Monitors", "Focus left monitor"),
    "output-focus-right": ("Monitors", "Focus right monitor"),
    "output-focus-up": ("Monitors", "Focus monitor above"),
    "output-focus-down": ("Monitors", "Focus monitor below"),
    "column-move-to-output-left": ("Monitors", "Move column to left monitor"),
    "column-move-to-output-right": ("Monitors", "Move column to right monitor"),
    "column-move-to-output-up": ("Monitors", "Move column to monitor above"),
    "column-move-to-output-down": ("Monitors", "Move column to monitor below"),
    # Size
    "window-cycle-primary-extent": ("Size", "Cycle column width presets"),
    "window-cycle-primary-extent-back": (
        "Size",
        "Cycle column width presets (reverse)",
    ),
    "window-cycle-secondary-extent": ("Size", "Cycle window height presets"),
    "window-set-primary-extent 1.0": ("Size", "Expand column to available width"),
    "window-set-secondary-extent 1.0": ("Size", "Reset window height"),
    "window-modify-primary-extent -0.1": ("Size", "Make column narrower"),
    "window-modify-primary-extent +0.1": ("Size", "Make column wider"),
    "window-modify-secondary-extent -0.1": ("Size", "Make window shorter"),
    "window-modify-secondary-extent +0.1": ("Size", "Make window taller"),
    "window-toggle-maximize": ("Size", "Maximize column"),
    "window-toggle-maximize-to-edges": ("Size", "Maximize to edges"),
    "window-toggle-fullscreen": ("Size", "Toggle fullscreen"),
    "window-toggle-pinned": ("Size", "Pin / unpin window"),
    # Window
    "window-close": ("Window", "Close window"),
    "window-minimize": ("Window", "Minimize window"),
    "window-restore-minimized": ("Window", "Restore minimized window"),
    # Media / audio / brightness
    "spawn noctalia msg volume-up": ("Media", "Volume up"),
    "spawn noctalia msg volume-down": ("Media", "Volume down"),
    "spawn noctalia msg volume-mute": ("Media", "Mute audio"),
    "spawn noctalia msg mic-mute": ("Media", "Mute microphone"),
    "spawn noctalia msg media toggle": ("Media", "Play / pause"),
    "spawn noctalia msg media stop": ("Media", "Stop media"),
    "spawn noctalia msg media next": ("Media", "Next track"),
    "spawn noctalia msg media previous": ("Media", "Previous track"),
    "spawn noctalia msg brightness-up": ("Media", "Brightness up"),
    "spawn noctalia msg brightness-down": ("Media", "Brightness down"),
    # Screenshots
    "spawn noctalia msg screenshot-region": ("Screenshots", "Screenshot region"),
    "spawn noctalia msg screenshot-window": ("Screenshots", "Screenshot window"),
    "spawn noctalia msg screenshot-fullscreen": ("Screenshots", "Screenshot screen"),
    # Session / system
    "spawn noctalia msg session lock": ("Session", "Lock screen"),
    "spawn noctalia msg panel-toggle session": ("Session", "Session menu"),
    "spawn pkill orca || exec orca": ("Session", "Toggle screen reader (Orca)"),
    "shortcuts-inhibit-toggle": ("Session", "Toggle shortcut passthrough"),
    "dpms-off": ("Session", "Power off monitors"),
    "keyboard-layout-next": ("Session", "Next keyboard layout"),
    "session-quit": ("Session", "Quit session"),
    "cheatsheet-open": ("Session", "Open keybind cheatsheet"),
    "cheatsheet-toggle": ("Session", "Toggle keybind cheatsheet"),
    "overview-open": ("Focus", "Open overview"),
}


def human_chord(chord: str) -> str:
    if chord.startswith("submap[resize],"):
        return "Resize: " + chord.removeprefix("submap[resize],")
    parts = chord.split("+")
    out = []
    for part in parts:
        if part == "Mod":
            out.append("Super")
        elif part in XF86_HUMAN:
            out.append(XF86_HUMAN[part])
        else:
            for name, short in KEY_ALIASES.items():
                if part == name:
                    part = short
                    break
            out.append(part)
    return "+".join(out)


def friendly(action: str) -> tuple[str, str]:
    if action in EXACT:
        return EXACT[action]
    if action.startswith("workspace-switch --index "):
        return "Workspaces", f"Go to workspace {action.rsplit(' ', 1)[-1]}"
    if action.startswith("column-move-to-workspace --index "):
        return "Workspaces", f"Move column to workspace {action.rsplit(' ', 1)[-1]}"
    if action.startswith("window-move-to-workspace --index "):
        return "Workspaces", f"Move window to workspace {action.rsplit(' ', 1)[-1]}"
    if action.startswith("scratchpad-toggle "):
        return "Shell", f"{action.rsplit(' ', 1)[-1].capitalize()} scratchpad"
    if action.startswith("workspace-set-layout "):
        return "Workspaces", "Change workspace layout"
    if action.startswith("window-modify-"):
        return "Size", action.replace("-", " ")
    if action.startswith("spawn "):
        return "Apps", "Open " + action.removeprefix("spawn ").strip()
    return "Window", action


def main() -> None:
    data = tomllib.loads(CONFIG.read_text())
    binds = data.get("keybinds", {})
    by_action: dict[str, list[str]] = {}
    for chord, value in binds.items():
        action = value["action"] if isinstance(value, dict) else value
        by_action.setdefault(action, []).append(chord)

    rows: dict[str, list[str]] = {c: [] for c in CATEGORY_ORDER}
    for action, chords in by_action.items():
        category, desc = friendly(action)
        title = " / ".join(dict.fromkeys(human_chord(c) for c in chords))
        rows.setdefault(category, []).append(f"{title}\t{category} · {desc}")

    for category in CATEGORY_ORDER:
        for line in sorted(
            rows.get(category, []), key=lambda s: s.split("\t", 1)[1].lower()
        ):
            print(line)
    for category, lines in rows.items():
        if category not in CATEGORY_ORDER:
            for line in lines:
                print(line)


if __name__ == "__main__":
    main()
