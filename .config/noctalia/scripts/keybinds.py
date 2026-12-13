#!/usr/bin/env python3
"""Generate launcher (/help) lines from the live Umbriel keybinds.

Reads ~/.config/umbriel/config.toml, maps known actions to friendly
descriptions, and prints "<chord>\t<description>" lines for Noctalia's
dmenu provider. Unknown actions fall back to their raw string.
"""

import pathlib
import tomllib

CONFIG = pathlib.Path.home() / ".config" / "umbriel" / "config.toml"

# Exact action -> friendly description (checked before patterns).
EXACT = {
    # Panels & launcher
    "spawn noctalia msg panel-toggle launcher": "Open app launcher",
    "spawn noctalia msg panel-toggle launcher /help": "Keybind help (searchable)",
    "spawn noctalia msg panel-toggle clipboard": "Clipboard history",
    "spawn noctalia msg panel-toggle session": "Session menu",
    "spawn noctalia msg dock-toggle": "Toggle dock",
    "spawn noctalia msg window-switcher hold": "Switch windows",
    "spawn noctalia msg window-switcher hold reverse": "Switch windows (reverse)",
    # Session & screenshots
    "spawn noctalia msg session lock": "Lock screen",
    "spawn noctalia msg screenshot-region": "Screenshot region",
    "spawn noctalia msg screenshot-window": "Screenshot window",
    "spawn noctalia msg screenshot-fullscreen": "Screenshot screen",
    # Media, volume & brightness
    "spawn noctalia msg volume-down": "Volume down",
    "spawn noctalia msg volume-mute": "Mute audio",
    "spawn noctalia msg volume-up": "Volume up",
    "spawn noctalia msg mic-mute": "Mute microphone",
    "spawn noctalia msg media next": "Next track",
    "spawn noctalia msg media previous": "Previous track",
    "spawn noctalia msg media stop": "Stop media",
    "spawn noctalia msg media toggle": "Play/pause media",
    "spawn noctalia msg brightness-down": "Brightness down",
    "spawn noctalia msg brightness-up": "Brightness up",
    # Apps
    "spawn alacritty": "Open terminal",
    "spawn firefox": "Open browser",
    "spawn gnome-terminal": "Open terminal",
    "spawn luciole": "Open files (Luciole)",
    # Overview, cheatsheet & submaps
    "cheatsheet-toggle": "Toggle keybind cheatsheet (raw list)",
    "overview-open": "Open overview",
    "overview-toggle": "Toggle overview",
    "overview-toggle spread": "Toggle window spread",
    "submap reset": "Exit resize mode",
    "submap resize": "Enter resize mode (HJKL/arrows, Esc exits)",
    # System
    "keyboard-layout-next": "Next keyboard layout",
    "session-quit": "Quit session",
    "shortcuts-inhibit-toggle": "Toggle shortcut passthrough (VM/games)",
    # Windows: focus & cycle
    "column-toggle-tabbed": "Toggle tabbed column",
    "layout-scroll-left": "Scroll layout left",
    "layout-scroll-right": "Scroll layout right",
    "window-focus-down": "Focus window down",
    "window-focus-last": "Toggle recent windows",
    "window-focus-left": "Focus window left",
    "window-focus-next": "Focus next window",
    "window-focus-or-output-left": "Focus window left (or left monitor)",
    "window-focus-or-output-right": "Focus window right (or right monitor)",
    "window-focus-or-workspace-down": "Focus window down / next workspace",
    "window-focus-or-workspace-up": "Focus window up / previous workspace",
    "window-focus-previous": "Focus previous window",
    "window-focus-right": "Focus window right",
    "window-focus-up": "Focus window up",
    "zoom-in": "Zoom in (magnify at pointer)",
    "zoom-out": "Zoom out (magnify at pointer)",
    "zoom-reset": "Reset zoom (magnify at pointer)",
    # Windows: state, sizing & snap regions
    "window-clear-region": "Restore window size/position",
    "window-close": "Close window",
    "window-minimize": "Minimize window",
    "window-restore-minimized": "Restore minimized window",
    "window-set-region bottom": "Snap window bottom",
    "window-set-region bottom_left": "Snap window bottom-left",
    "window-set-region bottom_right": "Snap window bottom-right",
    "window-set-region left": "Snap window left",
    "window-set-region right": "Snap window right",
    "window-set-region top": "Snap window top",
    "window-set-region top_left": "Snap window top-left",
    "window-set-region top_right": "Snap window top-right",
    "window-toggle-fullscreen": "Toggle fullscreen",
    "window-toggle-maximize": "Maximize / restore window",
    "window-toggle-maximize-to-edges": "Maximize to edges",
    "window-toggle-pinned": "Pin / unpin window",
    # Workspaces & outputs
    "window-move-to-output-left": "Move window to left monitor",
    "window-move-to-output-right": "Move window to right monitor",
    "window-move-to-workspace-next": "Move window to next workspace",
    "window-move-to-workspace-previous": "Move window to previous workspace",
    "workspace-next": "Next workspace",
    "workspace-previous": "Previous workspace",
    "workspace-toggle-show-desktop": "Show desktop / restore windows",
}

XF86 = {
    "XF86AudioRaiseVolume": "Volume up key",
    "XF86AudioLowerVolume": "Volume down key",
    "XF86AudioMute": "Mute key",
    "XF86AudioMicMute": "Microphone mute key",
    "XF86AudioPlay": "Play/pause key",
    "XF86AudioNext": "Next track key",
    "XF86AudioPrev": "Previous track key",
    "XF86AudioStop": "Stop key",
    "XF86MonBrightnessUp": "Brightness up key",
    "XF86MonBrightnessDown": "Brightness down key",
}


def friendly(action: str) -> str:
    if action in EXACT:
        return EXACT[action]
    if action.startswith("spawn noctalia msg panel-toggle control-center"):
        rest = action.rsplit(" ", 1)[-1]
        if rest != "control-center":
            return f"{rest.capitalize()} panel"
        return "Control Center"
    if action.startswith("workspace-switch --index "):
        return f"Go to workspace {action.rsplit(' ', 1)[-1]}"
    if action.startswith("window-move-to-workspace --index "):
        return f"Move window to workspace {action.rsplit(' ', 1)[-1]}"
    if action.startswith("scratchpad-toggle "):
        return f"{action.rsplit(' ', 1)[-1].capitalize()} scratchpad"
    if action.startswith("workspace-set-layout "):
        parts = action.split()
        if len(parts) > 2 and parts[1] == "toggle":
            modes = " / ".join(part.capitalize() for part in parts[2:])
            return f"Toggle workspace layout ({modes})"
        return f"Workspace layout: {parts[-1].capitalize()}"
    if action.startswith("window-modify-"):
        parts = action.split()
        direction = parts[0].removeprefix("window-modify-").replace("-", " ")
        amount = "coarse" if parts[-1] in ("-0.1", "+0.1", "0.1") else "fine"
        return f"Resize window {direction} ({amount})"
    if action.startswith("spawn "):
        return "Open " + action.removeprefix("spawn ").strip()
    return action


def human_chord(chord: str) -> str:
    if chord.startswith("submap[resize],"):
        return "Resize mode: " + chord.removeprefix("submap[resize],")
    if chord in XF86:
        return XF86[chord]
    human = chord.replace("Mod", "Super")
    human = human.replace("MouseMiddle", "Middle click")
    human = human.replace("MouseBack", "Back button")
    human = human.replace("MouseForward", "Forward button")
    return human


def main() -> None:
    data = tomllib.loads(CONFIG.read_text())
    binds = data.get("keybinds", {})
    for chord, value in binds.items():
        action = value["action"] if isinstance(value, dict) else value
        print(f"{human_chord(chord)}\t{friendly(action)}")


if __name__ == "__main__":
    main()
