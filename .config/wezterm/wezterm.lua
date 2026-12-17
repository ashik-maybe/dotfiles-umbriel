-- WezTerm — Noctalia theme. Shell inherits $SHELL.

local wezterm = require 'wezterm'
local mux = wezterm.mux
local config = wezterm.config_builder()


-- Colour scheme: rendered by Noctalia to ~/.config/wezterm/colors/Noctalia.toml.
config.color_scheme = "Noctalia"

-- Font: JetBrainsMono Nerd Font Mono, 12pt. Bold and italic follow the font.
config.font = wezterm.font 'JetBrainsMono Nerd Font Mono'
config.font_size = 12.0


-- Window: maximize at startup, full decorations, 1px padding, no tab bar for one tab.
config.window_decorations = 'TITLE | RESIZE'
config.window_padding = { left = 1, right = 1, top = 1, bottom = 1 }
config.window_close_confirmation = 'NeverPrompt'
config.adjust_window_size_when_changing_font_size = false
config.hide_tab_bar_if_only_one_tab = true

wezterm.on('gui-startup', function(cmd)
  local tab, pane, window = mux.spawn_window(cmd or {})
  window:gui_window():maximize()
end)


-- Cursor: blinking bar, pointer hides while typing.
config.default_cursor_style = 'BlinkingBar'
config.cursor_thickness = 2
config.hide_mouse_cursor_when_typing = true


-- Scrollback: 20000 lines, no scrollbar.
config.scrollback_lines = 20000
config.enable_scroll_bar = false


-- Bell: silent, like alacritty.
config.audible_bell = 'Disabled'


-- Keyboard: clipboard, font scaling, fullscreen. Same as alacritty, foot, and kitty.
config.keys = {
  { key = 'C', mods = 'CTRL|SHIFT', action = wezterm.action.CopyTo 'Clipboard' },
  { key = 'V', mods = 'CTRL|SHIFT', action = wezterm.action.PasteFrom 'Clipboard' },

  { key = '=', mods = 'CTRL|SHIFT', action = wezterm.action.IncreaseFontSize },
  { key = '+', mods = 'CTRL|SHIFT', action = wezterm.action.IncreaseFontSize },
  { key = '-', mods = 'CTRL|SHIFT', action = wezterm.action.DecreaseFontSize },
  { key = '0', mods = 'CTRL|SHIFT', action = wezterm.action.ResetFontSize },

  { key = 'F11', action = wezterm.action.ToggleFullScreen },
}

return config
