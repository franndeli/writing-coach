import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SKILL = Path(__file__).resolve().parent.parent / "skills" / "writing-coach"
sys.path.insert(0, str(SKILL / "scripts"))
import init_workspace as iw  # noqa: E402

TEMPLATE = SKILL / "assets" / "workspace"


class InitWorkspaceTest(unittest.TestCase):
    def test_creates_full_workspace(self):
        with tempfile.TemporaryDirectory() as d:
            ws = Path(d) / "writing"
            added, skipped = iw.init_workspace(ws, git=False)
            for rel in (".writing-coach", "AGENTS.md", "CLAUDE.md", "STYLE.md", "drafts/.gitkeep",
                        "samples/linkedin/.gitkeep", "samples/x/.gitkeep", "samples/blog/.gitkeep"):
                self.assertTrue((ws / rel).exists(), rel)
            self.assertEqual(skipped, [])

    def test_REQ_004_never_overwrites_existing_files(self):
        with tempfile.TemporaryDirectory() as d:
            ws = Path(d)
            (ws / "STYLE.md").write_text("my real style", encoding="utf-8")
            (ws / "samples" / "linkedin").mkdir(parents=True)
            (ws / "samples" / "linkedin" / "post.md").write_text("mine", encoding="utf-8")
            added, skipped = iw.init_workspace(ws, git=False)
            self.assertEqual((ws / "STYLE.md").read_text(encoding="utf-8"), "my real style")
            self.assertEqual((ws / "samples" / "linkedin" / "post.md").read_text(encoding="utf-8"), "mine")
            self.assertIn(Path("STYLE.md"), skipped)
            self.assertFalse((ws / "samples" / "linkedin" / ".gitkeep").exists())

    @unittest.skipUnless(shutil.which("git"), "git not installed")
    def test_REQ_005_workspace_is_local_git_without_remote(self):
        with tempfile.TemporaryDirectory() as d:
            ws = Path(d)
            iw.init_workspace(ws)
            remotes = subprocess.run(["git", "remote"], cwd=ws, capture_output=True, text=True, check=True).stdout
            self.assertTrue((ws / ".git").is_dir())
            self.assertEqual(remotes.strip(), "")

    def test_REQ_005_refuses_inside_skill(self):
        with self.assertRaises(ValueError):
            iw.init_workspace(TEMPLATE / "x", git=False)


class TemplateIsCleanTest(unittest.TestCase):
    def test_REQ_005_template_holds_no_writing(self):
        for folder in ("samples/linkedin", "samples/x", "samples/blog", "drafts"):
            names = sorted(p.name for p in (TEMPLATE / folder).iterdir())
            self.assertEqual(names, [".gitkeep"], f"{folder} must only hold .gitkeep, found {names}")

    def test_REQ_005_style_is_unfilled(self):
        self.assertIn("Not generated yet", (TEMPLATE / "STYLE.md").read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
