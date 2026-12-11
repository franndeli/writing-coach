import io
import shutil
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stderr
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
SKILL = ROOT / "skills" / "writing-coach"
sys.path.insert(0, str(SKILL / "scripts"))
import init_workspace as iw  # noqa: E402
from support import use_test_git_identity  # noqa: E402
from inputs import InputError  # noqa: E402

TEMPLATE = SKILL / "assets" / "workspace"


def snapshot(folder: Path) -> dict:
    return {p.relative_to(folder): p.read_bytes() for p in folder.rglob("*") if p.is_file() and ".git" not in p.parts}


use_test_git_identity()


class InitWorkspaceTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.ws = Path(self.tmp.name) / "writing"

    def tearDown(self):
        self.tmp.cleanup()

    def test_creates_full_workspace(self):
        added, skipped = iw.init_workspace(self.ws)
        for rel in (".writing-coach", "AGENTS.md", "CLAUDE.md", "STYLE.md", "drafts/.gitkeep",
                    "samples/linkedin/.gitkeep", "samples/x/.gitkeep", "samples/blog/.gitkeep"):
            self.assertTrue((self.ws / rel).is_file(), rel)
        self.assertEqual(skipped, [])

    def test_REQ_004_second_setup_changes_nothing(self):
        self.ws.mkdir()
        (self.ws / "STYLE.md").write_bytes(b"my real style\r\n")
        (self.ws / "samples" / "linkedin").mkdir(parents=True)
        (self.ws / "samples" / "linkedin" / "post.md").write_bytes("mine, caf\u00e9\n".encode("utf-8"))
        iw.init_workspace(self.ws)
        before = snapshot(self.ws)
        added, skipped = iw.init_workspace(self.ws)
        self.assertEqual(added, [])
        self.assertEqual(snapshot(self.ws), before)
        self.assertEqual((self.ws / "STYLE.md").read_bytes(), b"my real style\r\n")
        self.assertFalse((self.ws / "samples" / "linkedin" / ".gitkeep").exists())

    def git(self, *args) -> str:
        return subprocess.run(["git", *args], cwd=self.ws, capture_output=True, text=True, check=True).stdout

    def test_fresh_setup_commits_what_it_created(self):
        added, _ = iw.init_workspace(self.ws)
        committed = self.git("ls-files").split()
        self.assertEqual(sorted(committed), sorted(rel.as_posix() for rel in added))
        self.assertEqual(self.git("status", "--porcelain"), "")

    def test_setup_commits_only_the_files_it_added(self):
        self.ws.mkdir()
        self.git("init", "-q", "-b", "main")
        (self.ws / "notes.md").write_text("first\n", encoding="utf-8")
        self.git("add", "notes.md")
        self.git("commit", "-q", "-m", "mine")
        (self.ws / "notes.md").write_text("first\nchanged, not committed\n", encoding="utf-8")
        (self.ws / "idea.md").write_text("untracked\n", encoding="utf-8")
        (self.ws / "STYLE.md").write_text("my style, untracked\n", encoding="utf-8")
        added, skipped = iw.init_workspace(self.ws)
        self.assertIn(Path("STYLE.md"), skipped)
        last_commit = self.git("show", "--name-only", "--format=", "HEAD").split()
        self.assertEqual(sorted(last_commit), sorted(rel.as_posix() for rel in added))
        status = self.git("status", "--porcelain").splitlines()
        self.assertEqual(sorted(status), [" M notes.md", "?? STYLE.md", "?? idea.md"])

    def test_setup_with_nothing_to_add_makes_no_commit(self):
        iw.init_workspace(self.ws)
        head = self.git("rev-parse", "HEAD")
        added, _ = iw.init_workspace(self.ws)
        self.assertEqual(added, [])
        self.assertEqual(self.git("rev-parse", "HEAD"), head)

    def test_REQ_005_workspace_is_local_git_without_remote(self):
        iw.init_workspace(self.ws)
        remotes = subprocess.run(["git", "remote"], cwd=self.ws, capture_output=True, text=True, check=True).stdout
        self.assertTrue((self.ws / ".git").is_dir())
        self.assertEqual(remotes.strip(), "")

    def test_REQ_005_refuses_the_tool_checkout_root(self):
        with self.assertRaises(InputError):
            iw.init_workspace(ROOT)
        self.assertFalse((ROOT / ".writing-coach").exists())

    def test_REQ_005_refuses_any_folder_inside_the_skill(self):
        inside = SKILL / "scripts" / "my-writing"
        with self.assertRaises(InputError):
            iw.init_workspace(inside)
        self.assertFalse(inside.exists())

    def test_REQ_005_refuses_inside_a_skill_installed_on_its_own(self):
        installed = Path(self.tmp.name) / "agent-skills" / "writing-coach"
        shutil.copytree(SKILL, installed, ignore=shutil.ignore_patterns("__pycache__"))
        with self.assertRaises(InputError):
            iw.init_workspace(installed / "notes", skill_dir=installed)
        iw.init_workspace(self.ws, skill_dir=installed)
        self.assertTrue((self.ws / ".writing-coach").is_file())

    def test_missing_git_fails_before_writing(self):
        with mock.patch.object(iw.shutil, "which", return_value=None):
            with self.assertRaises(InputError):
                iw.init_workspace(self.ws)
            with redirect_stderr(io.StringIO()):
                self.assertEqual(iw.main([str(self.ws)]), 2)
        self.assertFalse(self.ws.exists())

    def test_failed_git_init_is_an_error(self):
        failed = subprocess.CompletedProcess(args=[], returncode=128, stdout="", stderr="fatal: nope")
        with mock.patch.object(iw.subprocess, "run", return_value=failed):
            with self.assertRaisesRegex(InputError, "nope"):
                iw.init_workspace(self.ws)

    def test_file_in_the_way_fails_before_writing(self):
        self.ws.mkdir()
        (self.ws / "samples").write_text("not a folder", encoding="utf-8")
        with self.assertRaisesRegex(InputError, "samples"):
            iw.init_workspace(self.ws)
        self.assertFalse((self.ws / ".writing-coach").exists())

    def test_target_that_is_a_file_fails(self):
        self.ws.write_text("x", encoding="utf-8")
        with self.assertRaises(InputError):
            iw.init_workspace(self.ws)


class TemplateIsCleanTest(unittest.TestCase):
    def test_REQ_005_template_holds_no_writing(self):
        for folder in ("samples/linkedin", "samples/x", "samples/blog", "drafts"):
            names = sorted(p.name for p in (TEMPLATE / folder).iterdir())
            self.assertEqual(names, [".gitkeep"], f"{folder} must only hold .gitkeep, found {names}")

    def test_REQ_005_style_is_unfilled(self):
        self.assertIn("Not generated yet", (TEMPLATE / "STYLE.md").read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
