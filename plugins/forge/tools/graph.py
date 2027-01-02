#!/usr/bin/env python3
"""Draw a game's notes as a graph Obsidian opens directly. Standard library only.

Usage: graph.py FORGE_FOLDER

Writes FORGE_FOLDER/Graph.canvas (JSON Canvas) from the [[wikilinks]] between
notes and prints, as JSON, notes with no link and links that lead nowhere.
"""

import argparse
import json
import math
import re
import sys
from pathlib import Path

LINK = re.compile(r"(?<!!)\[\[([^\]|#\n]+)[^\]\n]*\]\]")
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


def build(notes):
    """Return (shown notes, edges between them, broken links as 'note -> target')."""
    links, broken = set(), []
    for name, text in notes.items():
        for target in LINK.findall(text):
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


def vault_prefix(folder):
    """Path of the folder inside a larger vault, which canvas file names start with."""
    for root in [folder, *folder.parents]:
        if (root / ".obsidian").is_dir() and root != Path.home():
            inside = folder.relative_to(root).as_posix()
            return "" if inside == "." else inside + "/"
    return ""


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("folder", help="the game's forge folder")
    folder = Path(parser.parse_args(argv).folder).resolve()
    if not folder.is_dir():
        print(f"Not a folder: {folder}", file=sys.stderr)
        return 1
    notes = read_notes(folder)
    shown, edges, broken = build(notes)
    if not shown:
        print("No notes to draw yet.", file=sys.stderr)
        return 1
    target = folder / "Graph.canvas"
    drawing = canvas(shown, edges, notes, vault_prefix(folder))
    target.write_text(json.dumps(drawing, indent=1, ensure_ascii=False), encoding="utf-8")
    linked = {name for edge in edges for name in edge}
    print(json.dumps({"written": str(target), "notes": len(shown), "links": len(edges),
                      "unlinked": [n for n in shown if n not in linked], "broken": broken}, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
