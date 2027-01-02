import json
import os
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "plugins/forge/tools"))
import graph  # noqa: E402

NOTES = {
    "Home.md": "[[design]] [[notes/Muszle]]",
    "design.md": "Uses [[Muszle|shells]].",
    "notes/Muszle.md": "#item\nLinks: [[Iskry]], [[Nowhere]] ![[chart.svg]]",
    "notes/Iskry.md": "#currency\nLinks: [[Muszle#how]]",
    "notes/Latarnia.md": "#place",
}


class GraphTest(unittest.TestCase):
    def test_elements_links_and_problems(self):
        shown, edges, broken = graph.build(NOTES)
        self.assertEqual(shown, ["notes/Muszle.md", "notes/Iskry.md", "notes/Latarnia.md"])
        self.assertEqual(edges, [("notes/Iskry.md", "notes/Muszle.md")])
        self.assertEqual(broken, ["notes/Muszle.md -> Nowhere"])

    def test_without_element_notes_the_other_notes_are_drawn(self):
        shown, edges, _ = graph.build({"Home.md": "[[design]]", "design.md": "[[style]]",
                                       "state.md": "", "style.md": ""})
        self.assertEqual(shown, ["design.md", "style.md"])
        self.assertEqual(edges, [("design.md", "style.md")])

    def test_canvas_nodes_do_not_overlap(self):
        notes = {f"notes/{i}.md": "#item" for i in range(40)}
        drawing = graph.canvas(list(notes), [], notes)
        boxes = [(n["x"], n["y"]) for n in drawing["nodes"]]
        for i, a in enumerate(boxes):
            for b in boxes[i + 1:]:
                self.assertTrue(abs(a[0] - b[0]) >= graph.WIDTH or abs(a[1] - b[1]) >= graph.HEIGHT)

    def test_command_line_inside_a_larger_vault(self):
        with tempfile.TemporaryDirectory() as root:
            folder = Path(root, "Games", "forge")
            Path(root, ".obsidian").mkdir()
            for name, text in NOTES.items():
                (folder / name).parent.mkdir(parents=True, exist_ok=True)
                (folder / name).write_text(text, encoding="utf-8")
            with open(os.devnull, "w") as quiet:
                stdout, sys.stdout = sys.stdout, quiet
                try:
                    self.assertEqual(graph.main([str(folder)]), 0)
                finally:
                    sys.stdout = stdout
            drawing = json.loads((folder / "Graph.canvas").read_text(encoding="utf-8"))
            self.assertIn("Games/forge/notes/Iskry.md", [n["file"] for n in drawing["nodes"]])
            ids = {n["id"] for n in drawing["nodes"]}
            self.assertTrue(all(e["fromNode"] in ids and e["toNode"] in ids for e in drawing["edges"]))


if __name__ == "__main__":
    unittest.main()
