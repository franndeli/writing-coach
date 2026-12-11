import io
import os
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parent.parent / "skills" / "writing-coach" / "scripts"
sys.path.insert(0, str(SCRIPTS))
import init_workspace as iw  # noqa: E402
from support import use_test_git_identity  # noqa: E402
import save  # noqa: E402

DICTATION = "vale, lo de hoy\r\nconté 11 personas… \u201cdos\u201d decisiones, 'de verdad'\r\n$HOME `x`".encode("utf-8")
FIRST_ANSWER = "decidimos dejar el script \u2014 ¡por fin!\n".encode("utf-8")
SECOND_ANSWER = "llevábamos un mes".encode("utf-8")


use_test_git_identity()


class SaveTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.ws = Path(self.tmp.name) / "writing"
        iw.init_workspace(self.ws)
        self.cwd = os.getcwd()
        os.chdir(self.ws / "drafts")
        self.inbox = Path(self.tmp.name) / "inbox"
        self.inbox.mkdir()

    def tearDown(self):
        os.chdir(self.cwd)
        self.tmp.cleanup()

    def source(self, data: bytes, name: str = "in.txt") -> str:
        path = self.inbox / name
        path.write_bytes(data)
        return str(path)

    def run_cli(self, *argv) -> int:
        with redirect_stdout(io.StringIO()), redirect_stderr(io.StringIO()):
            return save.main(list(argv))

    def raw(self) -> Path:
        return self.ws / "drafts" / "meetings-tax" / "raw.md"

    def test_REQ_001_raw_is_saved_byte_for_byte(self):
        self.assertEqual(self.run_cli("raw", "meetings-tax", self.source(DICTATION)), 0)
        self.assertEqual(self.raw().read_bytes(), DICTATION)

    def test_REQ_001_reused_slug_never_replaces_raw(self):
        self.run_cli("raw", "meetings-tax", self.source(DICTATION))
        self.assertEqual(self.run_cli("raw", "meetings-tax", self.source(b"something else")), 2)
        self.assertEqual(self.raw().read_bytes(), DICTATION)

    def test_REQ_001_answers_are_appended_verbatim(self):
        self.run_cli("raw", "meetings-tax", self.source(DICTATION))
        self.assertEqual(self.run_cli("answer", "meetings-tax", self.source(FIRST_ANSWER, "a1.txt")), 0)
        self.assertEqual(self.run_cli("answer", "meetings-tax", self.source(SECOND_ANSWER, "a2.txt")), 0)
        answers = self.ws / "drafts" / "meetings-tax" / "answers.md"
        self.assertEqual(answers.read_bytes(), FIRST_ANSWER + b"\n" + SECOND_ANSWER)
        self.assertEqual(self.raw().read_bytes(), DICTATION)

    def test_answer_needs_a_raw_text(self):
        self.assertEqual(self.run_cli("answer", "meetings-tax", self.source(FIRST_ANSWER)), 2)

    def test_bad_input_is_refused(self):
        for data in (b"", b" \r\n\t", b"\xff\xfe broken"):
            self.assertEqual(self.run_cli("raw", "meetings-tax", self.source(data)), 2, data)
        self.assertEqual(self.run_cli("raw", "meetings-tax", str(self.inbox)), 2)
        self.assertEqual(self.run_cli("raw", "../escape", self.source(DICTATION)), 2)
        self.assertFalse(self.raw().exists())

    def test_outside_a_workspace_is_refused(self):
        os.chdir(self.inbox)
        self.assertEqual(self.run_cli("raw", "meetings-tax", self.source(DICTATION)), 2)

    def test_REQ_004_samples_never_replace_an_existing_one(self):
        folder = self.ws / "samples" / "linkedin"
        mine = "---\nplatform: linkedin\n---\n\nmine, caf\u00e9\r\n".encode("utf-8")
        (folder / "2026-03-10-meetings-tax.md").write_bytes(mine)
        (self.ws / "STYLE.md").write_bytes(b"# My filled style\n")
        iw.init_workspace(self.ws)
        self.assertEqual(self.run_cli("sample", "linkedin", "2026-03-10-meetings-tax", self.source(mine)), 0)
        self.assertEqual(sorted(p.name for p in folder.glob("*.md")), ["2026-03-10-meetings-tax.md"])
        self.assertEqual(self.run_cli("sample", "linkedin", "2026-03-10-meetings-tax", self.source(b"another post\n")), 0)
        self.assertEqual((folder / "2026-03-10-meetings-tax.md").read_bytes(), mine)
        self.assertEqual((folder / "2026-03-10-meetings-tax-2.md").read_bytes(), b"another post\n")
        self.assertEqual((self.ws / "STYLE.md").read_bytes(), b"# My filled style\n")

    def test_sample_platform_must_be_known(self):
        self.assertEqual(self.run_cli("sample", "facebook", "post", self.source(b"text\n")), 2)


if __name__ == "__main__":
    unittest.main()
