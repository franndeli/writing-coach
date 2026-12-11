import io
import re
import shutil
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "skills" / "writing-coach" / "scripts"))
import check_post as cp  # noqa: E402

ALEX = ROOT / "examples" / "alex"
DRAFT = ALEX / "drafts" / "meetings-tax"
PLATFORMS = ("linkedin", "x")


def check(post: Path) -> tuple[int, str]:
    with redirect_stdout(io.StringIO()) as out:
        code = cp.main([str(post)])
    return code, out.getvalue()


def body(sample: Path) -> str:
    return re.sub(r"\A---\n.*?\n---\n\n", "", sample.read_text(encoding="utf-8"), flags=re.DOTALL)


class ExampleTest(unittest.TestCase):
    def test_REQ_003_posts_only_use_alexs_numbers(self):
        for platform in PLATFORMS:
            code, out = check(DRAFT / f"post-{platform}.md")
            self.assertEqual(code, 0, out)

    def test_REQ_003_a_guessed_number_would_fail(self):
        with tempfile.TemporaryDirectory() as d:
            draft = Path(d)
            shutil.copy(DRAFT / "raw.md", draft / "raw.md")
            post = (DRAFT / "post-linkedin.md").read_text(encoding="utf-8").replace("11 people", "12 people")
            (draft / "post-linkedin.md").write_text(post, encoding="utf-8")
            self.assertEqual(check(draft / "post-linkedin.md")[0], 1)

    def test_approved_posts_became_samples(self):
        for platform in PLATFORMS:
            sample = ALEX / "samples" / platform / "2026-03-10-meetings-tax.md"
            self.assertEqual(body(sample), (DRAFT / f"post-{platform}.md").read_text(encoding="utf-8"))

    def test_example_is_fictional_and_marked(self):
        self.assertTrue((ALEX / ".writing-coach").exists())
        self.assertIn("fictional", (ROOT / "examples" / "README.md").read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
