"""Notebooks are committed without outputs: outputs can contain real data.

Checks the version git would commit (the index), not the file on disk, so running a notebook
without committing it is fine. Run: python -m unittest
"""
import json
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def git(*args):
    return subprocess.run(["git", "-C", str(ROOT), *args], capture_output=True, text=True, check=True).stdout


class NotebooksHaveNoOutputsTest(unittest.TestCase):
    def test_committed_notebooks_have_no_outputs(self):
        dirty = []
        for path in git("ls-files", "*.ipynb").splitlines():
            notebook = json.loads(git("show", f":{path}"))
            if any(cell.get("outputs") or cell.get("execution_count") for cell in notebook["cells"]):
                dirty.append(path)
        self.assertEqual(dirty, [], "Clear All Outputs and save these notebooks before committing")


if __name__ == "__main__":
    unittest.main()
