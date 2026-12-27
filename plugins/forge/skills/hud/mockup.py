#!/usr/bin/env python3
"""Draw a HUD layout on several devices and check it. Standard library only.

Usage: mockup.py HUD.json --out FOLDER

Writes one SVG per device and prints the problems found as JSON. Screen sizes,
reserved areas and minimum sizes are approximations for early design; the real
check is Studio's device emulator. The format is described in layout.md.
"""

import argparse
import json
import math
import os
import sys
from html import escape

TOP_BAR = 58  # offsets start below it, like Roblox's default safe area
# width, height in points, then areas the game's own HUD should keep clear
DEVICES = {
    "phone": (844, 390, {"Roblox top bar": (0, 0, 844, TOP_BAR), "thumbstick": (0, 210, 240, 180), "jump button": (704, 250, 140, 140)}),
    "tablet": (1180, 820, {"Roblox top bar": (0, 0, 1180, TOP_BAR), "thumbstick": (0, 580, 280, 240), "jump button": (980, 620, 200, 200)}),
    "computer": (1920, 1080, {"Roblox top bar": (0, 0, 1920, TOP_BAR)}),
    "console": (1920, 1080, {"Roblox top bar": (0, 0, 1920, TOP_BAR)}),
}
TOUCH = {"phone", "tablet"}
TV_MARGIN = 0.05  # share of each side a television may cut off
MIN_TOUCH = 44
MIN_TEXT = {"phone": 14, "tablet": 14, "computer": 14, "console": 24}
ANCHORS = {
    "top-left": (0, 0), "top": (0.5, 0), "top-right": (1, 0),
    "left": (0, 0.5), "center": (0.5, 0.5), "right": (1, 0.5),
    "bottom-left": (0, 1), "bottom": (0.5, 1), "bottom-right": (1, 1),
}
FIELDS = {"id", "kind", "label", "anchor", "offset", "size", "color", "text_color", "text_size", "devices", "per_device"}


class LayoutError(ValueError):
    pass


def _number(value):
    return isinstance(value, (int, float)) and not isinstance(value, bool) and math.isfinite(value)


def _text(value):
    return isinstance(value, str) and all(c >= " " and not "\ud800" <= c <= "\udfff" for c in value)


def _no_duplicates(pairs):
    keys = [key for key, _ in pairs]
    repeated = sorted({key for key in keys if keys.count(key) > 1})
    if repeated:
        raise LayoutError(f"'{repeated[0]}' appears twice")
    return dict(pairs)


def _pair(value, where, positive=False):
    ok = isinstance(value, list) and len(value) == 2 and all(_number(v) for v in value)
    if not ok or (positive and min(value) <= 0):
        raise LayoutError(f"{where} must be two {'positive ' if positive else ''}numbers")
    return value


def load(data):
    """Validate a layout and return {screen name: [element, ...]}."""
    screens = data.get("screens") if isinstance(data, dict) else None
    if not isinstance(screens, dict) or not screens:
        raise LayoutError("'screens' must be a non-empty object")
    if len({name.lower() for name in screens}) < len(screens):
        raise LayoutError("screen names must differ by more than capital letters")
    for screen, elements in screens.items():
        if not screen.replace("-", "").replace("_", "").isalnum() or not screen.isascii() or len(screen) > 40:
            raise LayoutError(f"screen name '{screen[:40]}' may hold up to 40 letters, digits, - and _")
        if not isinstance(elements, list) or not elements:
            raise LayoutError(f"{screen}: must be a non-empty list")
        seen = set()
        for element in elements:
            ident = element.get("id")
            if not _text(ident) or not ident or ident in seen:
                raise LayoutError(f"{screen}: every element needs a unique 'id'")
            seen.add(ident)
            overrides = element.get("per_device", {})
            if set(overrides) - set(DEVICES):
                raise LayoutError(f"{ident}: unknown device in 'per_device'")
            if any({"devices", "per_device", "id"} & set(o) for o in overrides.values()):
                raise LayoutError(f"{ident}: 'per_device' cannot change id, devices or per_device")
            for variant in [element] + [{**element, **o} for o in overrides.values()]:
                unknown = set(variant) - FIELDS
                if unknown:
                    raise LayoutError(f"{ident}: unknown field '{sorted(unknown)[0]}'")
                if variant.get("kind") not in ("button", "info", "panel"):
                    raise LayoutError(f"{ident}: 'kind' must be button, info or panel")
                for field in ("label", "color", "text_color"):
                    if not _text(variant.get(field, "")):
                        raise LayoutError(f"{ident}.{field} must be plain text")
                text_size = variant.get("text_size", 16)
                if not _number(text_size) or text_size <= 0:
                    raise LayoutError(f"{ident}.text_size must be a positive number")
                if variant.get("anchor") not in ANCHORS:
                    raise LayoutError(f"{ident}: unknown 'anchor'")
                _pair(variant.get("size"), f"{ident}.size", positive=True)
                _pair(variant.get("offset", [0, 0]), f"{ident}.offset")
                if set(variant.get("devices", [])) - set(DEVICES):
                    raise LayoutError(f"{ident}: unknown device in 'devices'")
    return screens


def place(element, device):
    """The element as it appears on a device, or None if it is not shown there."""
    if device not in element.get("devices", DEVICES):
        return None
    element = {**element, **element.get("per_device", {}).get(device, {})}
    width, height, _ = DEVICES[device]
    ax, ay = ANCHORS[element["anchor"]]
    w, h = element["size"]
    dx, dy = element.get("offset", [0, 0])  # positive values point into the screen
    x = ax * (width - w) + (-dx if ax == 1 else dx)
    y = TOP_BAR + ay * (height - TOP_BAR - h) + (-dy if ay == 1 else dy)
    return {**element, "box": (x, y, w, h)}


def _overlap(a, b):
    return a[0] < b[0] + b[2] and b[0] < a[0] + a[2] and a[1] < b[1] + b[3] and b[1] < a[1] + a[3]


def _inside(inner, outer):
    return (outer[0] <= inner[0] and outer[1] <= inner[1]
            and inner[0] + inner[2] <= outer[0] + outer[2] and inner[1] + inner[3] <= outer[1] + outer[3])


def check(screens):
    findings = []
    for screen, elements in screens.items():
        for device, (width, height, reserved) in DEVICES.items():
            placed = [p for p in (place(e, device) for e in elements) if p]

            def add(element, problem):
                findings.append({"screen": screen, "device": device, "element": element, "problem": problem})

            menu = any(p["kind"] == "panel" for p in placed)  # a menu hides movement controls
            for index, item in enumerate(placed):
                ident, (x, y, w, h) = item["id"], item["box"]
                if x < 0 or y < 0 or x + w > width or y + h > height:
                    add(ident, "off screen")
                elif device == "console" and (x < width * TV_MARGIN or y < height * TV_MARGIN
                                              or x + w > width * (1 - TV_MARGIN) or y + h > height * (1 - TV_MARGIN)):
                    add(ident, "outside the TV-safe area")
                for name, area in reserved.items():
                    if (not menu or name == "Roblox top bar") and _overlap(item["box"], area):
                        add(ident, f"covers the {name}")
                for other in placed[index + 1:]:
                    held = (item["kind"] == "panel" and _inside(other["box"], item["box"])
                            or other["kind"] == "panel" and _inside(item["box"], other["box"]))
                    if _overlap(item["box"], other["box"]) and not held:
                        add(ident, f"overlaps {other['id']}")
                if item["kind"] == "button" and device in TOUCH and min(w, h) < MIN_TOUCH:
                    add(ident, f"too small to tap ({min(w, h)} < {MIN_TOUCH})")
                if item.get("label") and (len(item["label"]) * item.get("text_size", 16) * 0.55 > w
                                          or item.get("text_size", 16) * 1.2 > h):
                    add(ident, "label may not fit")
                if item.get("label") and item.get("text_size", 16) < MIN_TEXT[device]:
                    add(ident, f"text too small ({item.get('text_size', 16)} < {MIN_TEXT[device]})")
    return findings


def draw(elements, device, title):
    width, height, reserved = DEVICES[device]
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}" font-family="sans-serif">',
           f'<rect width="{width}" height="{height}" fill="#2b2f38"/>']
    for name, (x, y, w, h) in reserved.items():
        out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#ffffff" opacity="0.08"/>'
                   f'<text x="{x + w / 2}" y="{y + h / 2}" fill="#aab" font-size="14" text-anchor="middle">{escape(name)}</text>')
    if device == "console":
        mx, my = width * TV_MARGIN, height * TV_MARGIN
        out.append(f'<rect x="{mx}" y="{my}" width="{width - 2 * mx}" height="{height - 2 * my}" fill="none" stroke="#aab" stroke-dasharray="8"/>')
    shown = [p for p in (place(e, device) for e in elements) if p]
    # panels behind their contents, larger panels behind smaller ones
    for item in sorted(shown, key=lambda p: (p["kind"] != "panel", -p["box"][2] * p["box"][3])):
        x, y, w, h = item["box"]
        size = item.get("text_size", 16)
        label_y = y + size * 1.4 if item["kind"] == "panel" else y + h / 2 + size * 0.35
        out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{min(min(w, h) * 0.25, 24)}" '
                   f'fill="{escape(str(item.get("color", "#3a86ff")))}" opacity="{1 if item["kind"] == "button" else 0.75}"/>'
                   f'<text x="{x + w / 2}" y="{label_y}" fill="{escape(str(item.get("text_color", "#fff")))}" font-size="{size}" text-anchor="middle">{escape(str(item.get("label", "")))}</text>')
    out.append(f'<text x="{width - 12}" y="20" fill="#aab" font-size="14" text-anchor="end">{escape(title)}</text></svg>')
    return "\n".join(out)


def write(screens, folder):
    os.makedirs(folder, exist_ok=True)
    page = ['<!doctype html><meta charset="utf-8"><title>HUD mockup</title>',
            '<body style="background:#111;color:#eee;font-family:sans-serif">']
    for screen, elements in screens.items():
        for device in DEVICES:
            name = f"{screen}-{device}.svg"
            with open(os.path.join(folder, name), "w", encoding="utf-8") as handle:
                handle.write(draw(elements, device, f"{screen}, {device}"))
            page.append(f'<h3>{escape(screen)}, {device}</h3><img src="{name}" style="max-width:100%">')
    with open(os.path.join(folder, "index.html"), "w", encoding="utf-8") as handle:
        handle.write("\n".join(page))


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("layout")
    parser.add_argument("--out", help="folder for one SVG per screen and device, plus index.html")
    args = parser.parse_args(argv)
    try:
        with open(args.layout, encoding="utf-8") as handle:
            screens = load(json.load(handle, object_pairs_hook=_no_duplicates))
        if args.out:
            write(screens, args.out)
    except (OSError, ValueError, AttributeError, TypeError) as error:
        print(f"Invalid layout: {error}", file=sys.stderr)
        return 1
    print(json.dumps({"findings": check(screens)}, indent=1, ensure_ascii=True))
    return 0


if __name__ == "__main__":
    sys.exit(main())
