#!/usr/bin/env bash
# Battery-low warning hook (see [hooks] in config.toml).
# Fires once when discharging crosses below the threshold.
# Input: NOCTALIA_BATTERY_PERCENT/STATE env vars (see [hooks]).
set -euo pipefail
threshold="${NOCTALIA_BATTERY_THRESHOLD:-20}"
state_dir="${XDG_STATE_HOME:-$HOME/.local/state}/noctalia"
state_file="$state_dir/battery-percent"
percent="${NOCTALIA_BATTERY_PERCENT:-}"
battery_state="${NOCTALIA_BATTERY_STATE:-unknown}"
[[ "$percent" =~ ^[0-9]+$ ]] || exit 0
mkdir -p "$state_dir"
previous=""
[[ -r "$state_file" ]] && previous="$(<"$state_file")"
printf '%s\n' "$percent" >"$state_file"
[[ "$battery_state" == "discharging" ]] || exit 0
[[ "$previous" =~ ^[0-9]+$ ]] || exit 0
if ((previous >= threshold && percent < threshold)); then
	notify-send -u critical "Battery low" "Battery is ${percent}%." 2>/dev/null ||
		logger -t noctalia-hooks "Battery low: ${percent}%"
fi
