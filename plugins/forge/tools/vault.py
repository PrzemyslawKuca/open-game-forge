#!/usr/bin/env python3
"""Add a folder to Obsidian's list of vaults, so it can be opened by link.

Usage: vault.py [--check] FOLDER

--check only reads: it prints 'already' or 'missing'.

Edits Obsidian's settings file (a format Obsidian does not document), so run it
only with the user's approval. Keeps a backup and refuses while Obsidian runs.
Standard library only.
"""

import argparse
import hashlib
import json
import os
import shutil
import subprocess
import sys
import time
from pathlib import Path


def settings_path():
    if sys.platform == "darwin":
        return Path.home() / "Library/Application Support/obsidian/obsidian.json"
    if os.name == "nt":
        return Path(os.environ.get("APPDATA", str(Path.home()))) / "obsidian/obsidian.json"
    return Path.home() / ".config/obsidian/obsidian.json"


def is_running():
    command = ["tasklist"] if os.name == "nt" else ["pgrep", "-xi", "obsidian"]
    try:
        result = subprocess.run(command, capture_output=True, text=True, timeout=20)
    except (OSError, subprocess.SubprocessError):
        return True  # cannot tell, so do not write
    return "obsidian.exe" in result.stdout.lower() if os.name == "nt" else result.returncode == 0


def known(folder, vaults):
    """Whether the folder, or a folder containing it, is a vault already."""
    for vault in vaults.values():
        if not isinstance(vault.get("path"), str) or not vault["path"]:
            continue
        root = Path(vault["path"]).resolve()
        if root == folder or root in folder.parents:
            return True
    return False


def load(settings):
    return json.loads(settings.read_text(encoding="utf-8")) if settings.exists() else {}


def register(folder, settings):
    """Return 'already' or 'added'. The folder, or a vault containing it, counts."""
    data = load(settings)
    vaults = data.setdefault("vaults", {})
    if known(folder, vaults):
        return "already"
    backup = settings.with_name(settings.name + ".forge-backup")
    if settings.exists() and not backup.exists():
        shutil.copy2(settings, backup)
    vaults[hashlib.sha256(str(folder).encode()).hexdigest()[:16]] = {
        "path": str(folder), "ts": int(time.time() * 1000)}
    temporary = settings.with_name(settings.name + ".tmp")
    temporary.write_text(json.dumps(data), encoding="utf-8")
    os.replace(temporary, settings)
    return "added"


def main(argv=None, settings=None, running=is_running):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("folder")
    parser.add_argument("--check", action="store_true", help="only say whether Obsidian knows the folder")
    options = parser.parse_args(argv)
    folder = Path(options.folder).resolve()
    settings = settings or settings_path()
    if not folder.is_dir():
        print(f"Not a folder: {folder}", file=sys.stderr)
        return 1
    try:
        if known(folder, load(settings).get("vaults", {})):
            print("already")
            return 0
        if options.check:
            print("missing")
            return 0
        if not settings.parent.is_dir():
            print("Obsidian has no settings yet: open it once, then quit it.", file=sys.stderr)
            return 1
        if running():
            print("Obsidian is running: quit it first, or add the folder by hand.", file=sys.stderr)
            return 2
        print(register(folder, settings))
    except (OSError, ValueError, AttributeError, TypeError) as error:
        print(f"Could not read Obsidian's settings, nothing changed: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
