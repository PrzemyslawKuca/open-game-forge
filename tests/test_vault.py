import contextlib
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "plugins/forge/tools"))
import vault  # noqa: E402


def run(folder, settings, running=False, options=()):
    out = io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(io.StringIO()):
        code = vault.main([*options, str(folder)], settings, lambda: running)
    return code, out.getvalue().strip()


class VaultTest(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name).resolve()
        self.folder = self.root / "game" / "forge"
        self.folder.mkdir(parents=True)
        self.settings = self.root / "obsidian.json"
        self.settings.write_text(json.dumps({"vaults": {"a": {"path": "/x", "ts": 1}}, "other": 5}))

    def test_adds_once_and_keeps_everything_else(self):
        before = self.settings.read_text()
        self.assertEqual(run(self.folder, self.settings), (0, "added"))
        self.assertEqual(run(self.folder, self.settings), (0, "already"))
        data = json.loads(self.settings.read_text())
        self.assertEqual(data["other"], 5)
        self.assertEqual({v["path"] for v in data["vaults"].values()}, {"/x", str(self.folder)})
        self.assertEqual(self.settings.with_name("obsidian.json.forge-backup").read_text(), before)

    def test_a_containing_vault_is_enough(self):
        self.settings.write_text(json.dumps({"vaults": {"a": {"path": str(self.root)}}}))
        self.assertEqual(run(self.folder, self.settings), (0, "already"))

    def test_a_known_folder_needs_no_quitting_and_check_only_reads(self):
        before = self.settings.read_text()
        self.assertEqual(run(self.folder, self.settings, options=["--check"]), (0, "missing"))
        self.assertEqual(self.settings.read_text(), before)
        run(self.folder, self.settings)
        self.assertEqual(run(self.folder, self.settings, running=True), (0, "already"))

    def test_writes_nothing_while_running_or_on_a_broken_file(self):
        before = self.settings.read_text()
        self.assertEqual(run(self.folder, self.settings, running=True)[0], 2)
        self.assertEqual(self.settings.read_text(), before)
        self.settings.write_text("not json")
        self.assertEqual(run(self.folder, self.settings)[0], 1)
        self.assertEqual(self.settings.read_text(), "not json")


if __name__ == "__main__":
    unittest.main()
