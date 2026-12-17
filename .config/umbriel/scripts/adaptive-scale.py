#!/usr/bin/env python3
"""Adaptive display scaling for Umbriel (GNOME-style, login-time).

Umbriel defaults every output to scale 1.0; unlike GNOME/mutter it does
not guess a scale from panel DPI. This autostart script closes that gap:
it reads `umbriel outputs --json`, computes DPI per output from the
current mode and physical size, buckets it to a scale factor, and
applies it at runtime via `umbriel config set output.<name>.scale <x>`.

Runtime-only: nothing is written to config files. A later config-file
reload that changes output settings reasserts file values — re-run this
script after such a reload. Mid-session monitor hotplug is not watched;
re-run manually after plugging in a different display. Opt out with
UMBRIEL_NO_ADAPTIVE=1 in the session environment. Fail-safe by design:
missing data or any error simply skips that output (scale stays 1.0).

Usage: adaptive-scale.py [--dry-run]
"""

import json
import os
import subprocess
import sys


def bucket(dpi: float) -> float:
    """GNOME-ish scale buckets by panel DPI."""
    if dpi <= 110:
        return 1.0
    if dpi <= 180:
        return 1.25
    if dpi <= 220:
        return 1.5
    if dpi <= 260:
        return 1.75
    return 2.0


def main() -> int:
    if os.environ.get("UMBRIEL_NO_ADAPTIVE"):
        print("adaptive-scale: disabled via UMBRIEL_NO_ADAPTIVE")
        return 0
    dry_run = "--dry-run" in sys.argv
    try:
        raw = subprocess.check_output(
            ["umbriel", "outputs", "--json"], text=True, timeout=10
        )
        outputs = json.loads(raw)
    except Exception as exc:  # subprocess/JSON errors must never block login
        print(f"adaptive-scale: cannot read outputs ({exc}); skipping", file=sys.stderr)
        return 0

    for out in outputs:
        try:
            if not out.get("enabled", True):
                continue
            phys = out.get("physical_size") or {}
            width_mm = phys.get("width_mm") or 0
            modes = out.get("modes") or []
            current = next((m for m in modes if m.get("current")), None)
            name = out.get("name") or out.get("config_name")
            if not width_mm or not current or not name:
                continue
            dpi = current["width"] / (width_mm / 25.4)
            want = bucket(dpi)
            have = out.get("scale", 1.0)
            label = (
                f"{name}: {current['width']}x{current['height']} "
                f"@ {width_mm}mm = {dpi:.0f}dpi -> scale {want}"
            )
            if dry_run:
                print(f"{label} (now {have}) [dry-run]")
            elif want != have:
                res = subprocess.run(
                    ["umbriel", "config", "set", f"output.{name}.scale", str(want)],
                    text=True,
                    capture_output=True,
                )
                if res.returncode != 0:
                    err = res.stderr.strip() or "unknown error"
                    print(
                        f"adaptive-scale: cannot set scale for {name} ({err}); skipping",
                        file=sys.stderr,
                    )
                    continue
                print(f"adaptive-scale: {label} (was {have})")
        except Exception:
            continue
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
