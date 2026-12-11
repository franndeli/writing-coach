import io
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "skills" / "writing-coach" / "scripts"))
import check_post as cp  # noqa: E402

RAW = "conté 11 personas en la sala durante 45 minutos. borramos unas 2.000 líneas\n"


class CheckPostTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.draft = Path(self.tmp.name)
        (self.draft / "raw.md").write_text(RAW, encoding="utf-8")

    def tearDown(self):
        self.tmp.cleanup()

    def run_cli(self, post: str, platform: str = "linkedin") -> tuple[int, str]:
        path = self.draft / f"post-{platform}.md"
        path.write_text(post, encoding="utf-8")
        with redirect_stdout(io.StringIO()) as out, redirect_stderr(io.StringIO()):
            code = cp.main([str(path)])
        return code, out.getvalue()

    def test_REQ_003_numbers_from_the_raw_text_pass(self):
        self.assertEqual(self.run_cli("11 people for 45 minutes. We deleted about 2,000 lines.")[0], 0)

    def test_REQ_003_number_not_in_the_writers_material_fails(self):
        code, out = self.run_cli("12 people for 45 minutes, and 3 decisions.")
        self.assertEqual(code, 1)
        self.assertIn("✗ 12:", out)
        self.assertIn("✗ 3:", out)
        self.assertNotIn("✗ 45", out)

    def test_REQ_003_numbers_from_the_answers_pass(self):
        (self.draft / "answers.md").write_text("llevábamos 30 días\n", encoding="utf-8")
        self.assertEqual(self.run_cli("We had been at it for 30 days.")[0], 0)

    def test_spelled_out_numbers_are_not_checked(self):
        self.assertEqual(self.run_cli("Twelve people, three decisions.")[0], 0)

    def test_x_post_over_280_characters_fails(self):
        self.assertEqual(self.run_cli("a" * 280, "x")[0], 0)
        code, out = self.run_cli("a" * 281, "x")
        self.assertEqual(code, 1)
        self.assertIn("281 characters", out)

    def test_every_post_of_an_x_thread_is_checked(self):
        code, out = self.run_cli("short first post\n\n---\n\n" + "b" * 300 + "\n---\nshort third", "x")
        self.assertEqual(code, 1)
        self.assertIn("post 2 of the thread has 300", out)

    def test_other_platforms_have_no_length_limit(self):
        self.assertEqual(self.run_cli("a" * 3000, "linkedin")[0], 0)

    def test_bad_input_is_an_error_not_a_crash(self):
        self.assertEqual(self.run_cli("   \n")[0], 2)
        (self.draft / "post-blog.md").write_bytes(b"\xff\xfe")
        with redirect_stderr(io.StringIO()):
            self.assertEqual(cp.main([str(self.draft / "post-blog.md")]), 2)
        (self.draft / "raw.md").write_text("", encoding="utf-8")
        self.assertEqual(self.run_cli("11 people")[0], 2)
        (self.draft / "raw.md").unlink()
        self.assertEqual(self.run_cli("11 people")[0], 2)
        (self.draft / "raw.md").mkdir()
        self.assertEqual(self.run_cli("11 people")[0], 2)

    def test_post_must_be_named_after_its_platform(self):
        (self.draft / "final.md").write_text("11 people\n", encoding="utf-8")
        with redirect_stderr(io.StringIO()):
            self.assertEqual(cp.main([str(self.draft / "final.md")]), 2)


if __name__ == "__main__":
    unittest.main()
