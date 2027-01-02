#!/usr/bin/env python3
"""Draw a game's notes as a graph Obsidian opens directly. Standard library only.

Usage: graph.py FORGE_FOLDER

Writes FORGE_FOLDER/Graph.canvas (JSON Canvas) from the [[wikilinks]] between
notes and prints, as JSON, notes with no link and links that lead nowhere.
"""

import argparse
import hashlib
import json
import math
import re
import sys
from pathlib import Path

import vault

LINK = re.compile(r"(?<!!)\[\[([^\]|#\\\n]+)[^\]\n]*\]\]")
CODE = re.compile(r"```.*?```|`[^`\n]*`", re.S)
OTHER_FILE = re.compile(r"\.(canvas|json|csv|svg|png|jpe?g|html|rbxlx?)$", re.I)
TAG = re.compile(r"(?<!\S)#(mechanic|currency|place|character|item|system|screen)\b")
COLORS = {"mechanic": "5", "currency": "3", "place": "4", "character": "6",
          "item": "2", "system": "1", "screen": "5"}
SKIPPED = {"home", "state"}  # they link to everything, or to nothing of the game
WIDTH, HEIGHT = 300, 200


def read_notes(folder):
    return {path.relative_to(folder).as_posix(): path.read_text(encoding="utf-8", errors="replace")
            for path in sorted(folder.rglob("*.md"))
            if not any(part.startswith(".") for part in path.relative_to(folder).parts)}


def resolve(target, notes):
    wanted = target.strip().lower()
    wanted = wanted[:-3] if wanted.endswith(".md") else wanted
    for name in notes:
        stem = name[:-3].lower()
        if stem == wanted or stem.endswith("/" + wanted) or wanted.endswith("/" + stem):
            return name
    return None


def linked_notes(notes):
    """Notes with a link to or from another note; the start page does not count."""
    linked = set()
    for name, text in notes.items():
        if Path(name).stem.lower() == "home":
            continue
        for target in LINK.findall(CODE.sub("", text)):
            found = resolve(target, notes)
            if found and found != name:
                linked.update((name, found))
    return linked


def build(notes):
    """Return (shown notes, edges between them, broken links as 'note -> target')."""
    links, broken = set(), []
    for name, text in notes.items():
        for target in LINK.findall(CODE.sub("", text)):
            if OTHER_FILE.search(target.strip()):
                continue
            found = resolve(target, notes)
            if found is None:
                broken.append(f"{name} -> {target.strip()}")
            elif found != name:
                links.add(tuple(sorted((name, found))))
    elements = [n for n in notes if n.startswith("notes/")]
    shown = elements or [n for n in notes if Path(n).stem.lower() not in SKIPPED]
    edges = sorted(edge for edge in links if edge[0] in shown and edge[1] in shown)
    return shown, edges, broken


def tag_of(text):
    match = TAG.search(text)
    return match.group(1) if match else ""


def layout(shown, notes):
    """Notes on a circle, grouped by kind, so links cross the middle."""
    ordered = sorted(shown, key=lambda n: (tag_of(notes[n]), n))
    radius = max(450, len(ordered) * (WIDTH + 60) / (2 * math.pi))
    places = {}
    for index, name in enumerate(ordered):
        angle = 2 * math.pi * index / len(ordered) - math.pi / 2
        places[name] = (round(radius * math.cos(angle)), round(radius * math.sin(angle)))
    return places


def _side(start, end):
    dx, dy = end[0] - start[0], end[1] - start[1]
    if abs(dx) > abs(dy):
        return "right" if dx > 0 else "left"
    return "bottom" if dy > 0 else "top"


def canvas(shown, edges, notes, prefix=""):
    places = layout(shown, notes)
    ids = {name: f"n{index}" for index, name in enumerate(shown)}
    nodes = []
    for name in shown:
        node = {"id": ids[name], "type": "file", "file": prefix + name, "x": places[name][0],
                "y": places[name][1], "width": WIDTH, "height": HEIGHT}
        if tag_of(notes[name]):
            node["color"] = COLORS[tag_of(notes[name])]
        nodes.append(node)
    lines = [{"id": f"e{index}", "fromNode": ids[a], "toNode": ids[b],
              "fromSide": _side(places[a], places[b]), "toSide": _side(places[b], places[a]),
              "fromEnd": "none", "toEnd": "none"} for index, (a, b) in enumerate(edges)]
    return {"nodes": nodes, "edges": lines}


def vault_prefix(folder, settings):
    """Path of the folder inside a larger Obsidian vault, which canvas file names start with."""
    try:
        vaults = json.loads(settings.read_text(encoding="utf-8"))["vaults"].values()
        roots = [Path(v["path"]).resolve() for v in vaults if isinstance(v.get("path"), str)]
    except (OSError, ValueError, KeyError, TypeError, AttributeError):
        return ""
    for root in sorted(roots, key=lambda r: len(r.parts), reverse=True):
        if root == folder:
            return ""
        if root in folder.parents:
            return folder.relative_to(root).as_posix() + "/"
    return ""


def arrangement(drawing, prefix):
    """What a person can change by hand, ignoring how the file is formatted."""
    return sorted(json.dumps([str(n.get("file", "")).removeprefix(prefix), n.get("text"), n.get("label"),
                              n.get("x"), n.get("y"), n.get("width"), n.get("height")])
                  for n in drawing.get("nodes", [])) + [len(drawing.get("edges", []))]


def fingerprint(drawing, prefix):
    return hashlib.sha256(json.dumps(arrangement(drawing, prefix)).encode()).hexdigest()


def changed_by_hand(target, stamp, prefix):
    if not target.exists():
        return False
    try:
        current = json.loads(target.read_text(encoding="utf-8"))
        return stamp.read_text(encoding="utf-8") != fingerprint(current, prefix)
    except (OSError, ValueError, TypeError, AttributeError):
        return True


def main(argv=None, settings=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("folder", help="the game's forge folder")
    parser.add_argument("--replace", action="store_true", help="redraw even if the drawing was changed by hand")
    options = parser.parse_args(argv)
    folder = Path(options.folder).resolve()
    if not folder.is_dir():
        print(f"Not a folder: {folder}", file=sys.stderr)
        return 1
    notes = read_notes(folder)
    shown, edges, broken = build(notes)
    if not shown:
        print("No notes to draw yet.", file=sys.stderr)
        return 1
    target, stamp = folder / "Graph.canvas", folder / ".graph-stamp"
    prefix = vault_prefix(folder, settings or vault.settings_path())
    if not options.replace and changed_by_hand(target, stamp, prefix):
        print("Graph.canvas was changed by hand; left as it is. Use --replace to redraw.", file=sys.stderr)
        return 2
    drawing = canvas(shown, edges, notes, prefix)
    target.write_text(json.dumps(drawing, indent=1, ensure_ascii=False), encoding="utf-8")
    stamp.write_text(fingerprint(drawing, prefix), encoding="utf-8")
    linked = linked_notes(notes)
    print(json.dumps({"written": str(target), "notes": len(shown), "links": len(edges),
                      "unlinked": [n for n in shown if n not in linked], "broken": broken}, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
