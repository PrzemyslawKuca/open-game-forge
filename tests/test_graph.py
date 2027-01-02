import contextlib
import io
import json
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

    def test_escaped_pipes_code_and_other_files_are_not_broken(self):
        notes = {"notes/a.md": "| [[b\\|bee]] | `[[x]]` [[Graph.canvas]] [[hud.json]]", "notes/b.md": ""}
        _, edges, broken = graph.build(notes)
        self.assertEqual((edges, broken), ([("notes/a.md", "notes/b.md")], []))

    def test_a_link_to_the_design_counts_as_linked(self):
        notes = {"notes/a.md": "[[design]]", "design.md": "", "Home.md": "[[notes/b]]", "notes/b.md": ""}
        self.assertEqual(graph.linked_notes(notes), {"notes/a.md", "design.md"})

    def draw(self, folder, settings, *options):
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            return graph.main([str(folder), *options], settings)

    def test_inside_a_larger_vault_and_keeps_hand_changes(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary).resolve()
            folder, settings = root / "Games" / "forge", root / "obsidian.json"
            settings.write_text(json.dumps({"vaults": {"a": {"path": str(root)}, "b": {}}}))
            for name, text in NOTES.items():
                (folder / name).parent.mkdir(parents=True, exist_ok=True)
                (folder / name).write_text(text, encoding="utf-8")
            self.assertEqual(self.draw(folder, settings), 0)
            target = folder / "Graph.canvas"
            drawing = json.loads(target.read_text(encoding="utf-8"))
            self.assertIn("Games/forge/notes/Iskry.md", [n["file"] for n in drawing["nodes"]])
            target.write_text(json.dumps(drawing), encoding="utf-8")  # only reformatted
            self.assertEqual(self.draw(folder, settings), 0)
            drawing["nodes"][0]["x"] += 10
            target.write_text(json.dumps(drawing), encoding="utf-8")
            self.assertEqual(self.draw(folder, settings), 2)
            self.assertEqual(json.loads(target.read_text(encoding="utf-8")), drawing)
            self.assertEqual(self.draw(folder, settings, "--replace"), 0)


if __name__ == "__main__":
    unittest.main()
