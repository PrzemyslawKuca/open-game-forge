import json
import os
import sys
import tempfile
import unittest
from pathlib import Path
from xml.dom.minidom import parseString

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "plugins/forge/skills/hud"))
import mockup  # noqa: E402


def element(**changes):
    base = {"id": "shop", "kind": "button", "label": "Shop", "anchor": "right",
            "offset": [120, -40], "size": [120, 64], "text_size": 24}
    base.update(changes)
    return base


def problems(*elements, device=None):
    found = mockup.check(mockup.load({"screens": {"play": list(elements)}}))
    return {f["problem"] for f in found if device in (None, f["device"])}


class MockupTest(unittest.TestCase):
    def test_a_sensible_button_has_no_problems(self):
        self.assertEqual(set(), problems(element()))

    def test_offsets_point_into_the_screen(self):
        box = mockup.place(element(anchor="bottom-right", offset=[10, 20]), "phone")["box"]
        self.assertEqual(box, (844 - 120 - 10, 390 - 64 - 20, 120, 64))
        top = mockup.place(element(anchor="top", offset=[0, 8]), "phone")["box"]
        self.assertEqual(top[1], mockup.TOP_BAR + 8)

    def test_reserved_areas_only_matter_where_they_exist(self):
        corner = element(anchor="bottom-right", offset=[0, 0])
        self.assertIn("covers the jump button", problems(corner, device="phone"))
        self.assertNotIn("covers the jump button", problems(corner, device="computer"))

    def test_small_buttons_and_text(self):
        found = problems(element(size=[30, 30], text_size=10), device="phone")
        self.assertTrue(any(p.startswith("too small to tap") for p in found))
        self.assertTrue(any(p.startswith("text too small") for p in found))

    def test_overlap_and_off_screen(self):
        self.assertIn("overlaps b", problems(element(id="a"), element(id="b")))
        self.assertIn("off screen", problems(element(offset=[-50, 0])))

    def test_tv_safe_area(self):
        self.assertIn("outside the TV-safe area", problems(element(offset=[10, 0]), device="console"))

    def test_a_menu_panel_holds_its_contents(self):
        panel = element(id="window", kind="panel", label="Shop", anchor="center", offset=[0, 0], size=[600, 260])
        buy = element(id="buy", anchor="center", offset=[0, 0])
        self.assertEqual(set(), problems(panel, buy, device="phone"))
        outside = element(id="buy", anchor="center", offset=[300, 0])
        self.assertIn("overlaps buy", problems(panel, outside, device="phone"))

    def test_long_labels(self):
        self.assertIn("label may not fit", problems(element(label="x" * 40)))

    def test_the_documented_example_is_clean(self):
        text = (Path(mockup.__file__).parent / "layout.md").read_text(encoding="utf-8")
        example = json.loads(text.split("```json")[1].split("```")[0])
        self.assertEqual([], mockup.check(mockup.load(example)))

    def test_per_device_override_and_device_list(self):
        small = element(per_device={"phone": {"size": [30, 30]}}, devices=["phone"])
        self.assertIsNone(mockup.place(small, "computer"))
        self.assertEqual(mockup.place(small, "phone")["box"][2:], (30, 30))

    def test_invalid_layouts_are_rejected(self):
        for bad in ({}, {"screens": {}}, {"screens": {"../x": [element()]}},
                    {"screens": {"play": [element(), element()]}},
                    {"screens": {"play": [element(anchor="middle")]}},
                    {"screens": {"play": [element(sise=[1, 1])]}},
                    {"screens": {"play": [element(size=[0, 10])]}},
                    {"screens": {"play": [element(devices=["watch"])]}},
                    {"screens": {"play": [element()], "Play": [element()]}},
                    {"screens": {"play": []}},
                    {"screens": {"play": [element(label=None)]}},
                    {"screens": {"play": [element(label="\u0001")]}},
                    {"screens": {"play": [element(size=[float("nan"), 10])]}},
                    {"screens": {"play": [element(per_device={"phone": {"devices": []}})]}},
                    {"screens": {"play": [element(text_size="24")]}},
                    {"screens": {"play": [element(per_device={"phone": {"text_size": 0}})]}}):
            with self.assertRaises(mockup.LayoutError):
                mockup.load(bad)

    def test_command_line_writes_valid_files(self):
        with tempfile.TemporaryDirectory() as folder:
            path, out = os.path.join(folder, "hud.json"), os.path.join(folder, "mock")
            Path(path).write_text(json.dumps({"screens": {"play": [element(label="<&>")]}}), encoding="utf-8")
            with open(os.devnull, "w") as quiet:
                stdout, sys.stdout = sys.stdout, quiet
                try:
                    self.assertEqual(mockup.main([path, "--out", out]), 0)
                finally:
                    sys.stdout = stdout
            for device in mockup.DEVICES:
                parseString(Path(out, f"play-{device}.svg").read_text(encoding="utf-8"))
            self.assertTrue(Path(out, "index.html").exists())


if __name__ == "__main__":
    unittest.main()
