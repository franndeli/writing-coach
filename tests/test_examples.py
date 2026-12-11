import io
import re
import sys
import unittest
from contextlib import redirect_stdout
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "skills" / "writing-coach" / "scripts"))
import check_words as cw  # noqa: E402

ALEX = ROOT / "examples" / "alex"
DRAFT = ALEX / "drafts" / "meetings-tax"
PLATFORMS = ("linkedin", "x")


def check(post: Path) -> tuple[int, str]:
    with redirect_stdout(io.StringIO()) as out:
        code = cw.main([str(post)])
    return code, out.getvalue()


def without_markers(text: str) -> str:
    return text.replace("{+", "").replace("+}", "")


def body(sample: Path) -> str:
    return re.sub(r"\A---\n.*?\n---\n\n", "", sample.read_text(encoding="utf-8"), flags=re.DOTALL)


class ExampleTest(unittest.TestCase):
    def test_REQ_002_posts_mark_every_added_word(self):
        for platform in PLATFORMS:
            code, out = check(DRAFT / f"post-{platform}.md")
            self.assertEqual(code, 0, out)
            self.assertIn("Added by the coach", out)

    def test_final_is_the_post_without_markers(self):
        for platform in PLATFORMS:
            post = (DRAFT / f"post-{platform}.md").read_text(encoding="utf-8")
            self.assertEqual((DRAFT / f"final-{platform}.md").read_text(encoding="utf-8"), without_markers(post))

    def test_approved_finals_became_samples(self):
        for platform in PLATFORMS:
            sample = ALEX / "samples" / platform / "2026-03-10-meetings-tax.md"
            self.assertEqual(body(sample), (DRAFT / f"final-{platform}.md").read_text(encoding="utf-8"))

    def test_x_post_fits_one_post(self):
        self.assertLessEqual(len((DRAFT / "final-x.md").read_text(encoding="utf-8").strip()), 280)

    def test_example_is_fictional_and_marked(self):
        self.assertTrue((ALEX / ".writing-coach").exists())
        self.assertIn("fictional", (ROOT / "examples" / "README.md").read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
