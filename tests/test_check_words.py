import io
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "skills" / "writing-coach" / "scripts"))
import check_words as cw  # noqa: E402

GLUE = cw.load_glue()

RAW = """I quit my job last year. Honestly, it was terrifying.

Most managers think meetings are productive. They are not.
The real cost is context switching, not the hour itself.
Why? Because deep work dies in fragments.
"""


def check(post, *sources):
    src = cw.build_source([cw.strip_markdown(s) for s in (sources or (RAW,))], GLUE)
    return cw.check_post(post, src, GLUE)


def unmarked(post, *sources):
    return [span for _, span in check(post, *sources).unmarked]


def run_cli(draft: Path, post: str, answers: str = "") -> tuple[int, str]:
    (draft / "raw.md").write_text(RAW, encoding="utf-8")
    if answers:
        (draft / "answers.md").write_text(answers, encoding="utf-8")
    (draft / "post-linkedin.md").write_text(post, encoding="utf-8")
    with redirect_stdout(io.StringIO()) as out:
        code = cw.main([str(draft / "post-linkedin.md")])
    return code, out.getvalue()


class WriterWordsTest(unittest.TestCase):
    def test_reordered_sentences_pass(self):
        post = "Deep work dies in fragments.\n\nThe real cost is context switching, not the hour itself."
        self.assertEqual(unmarked(post), [])

    def test_short_whole_clause_passes(self):
        self.assertEqual(unmarked("Why? Honestly, it was terrifying."), [])

    def test_markdown_and_curly_quotes_ignored(self):
        post = "## Deep work dies in fragments\n\n- **Honestly**, it was terrifying.\n- They’re not… wait: they are not."
        self.assertEqual(unmarked(post, RAW.replace("They are not.", "They are not. They're not.")), ["wait"])

    def test_synonym_swap_flagged(self):
        self.assertTrue(any("believe" in s for s in unmarked("Most managers believe meetings are productive.")))

    def test_word_salad_from_writer_vocabulary_flagged(self):
        self.assertNotEqual(unmarked("Managers quit meetings."), [])


class AddedWordsTest(unittest.TestCase):
    def test_REQ_002_added_words_are_listed(self):
        post = "{+Here's the thing nobody tells you:+} deep work dies in fragments.\nWhy? {+Simple.+}"
        report = check(post)
        self.assertEqual(report.added, [(1, "Here's the thing nobody tells you:"), (2, "Simple.")])
        self.assertEqual(report.unmarked, [])
        self.assertTrue(report.ready)

    def test_REQ_002_unmarked_invented_words_fail(self):
        report = check("Here's the thing nobody tells you: deep work dies in fragments.")
        self.assertFalse(report.ready)
        self.assertIn("here's", report.unmarked[0][1])

    def test_REQ_002_connectors_are_not_exempt(self):
        self.assertEqual(unmarked("Most managers think meetings are productive, but they are not."), ["but"])
        report = check("Most managers think meetings are productive, {+but+} they are not.")
        self.assertEqual((report.added, report.unmarked), ([(1, "but")], []))

    def test_REQ_003_open_question_means_not_ready(self):
        report = check("Deep work dies in fragments. [ASK: what changed your mind?]")
        self.assertEqual(report.questions, [(1, "[ASK: what changed your mind?]")])
        self.assertEqual(report.unmarked, [])
        self.assertFalse(report.ready)

    def test_REQ_003_added_number_fails(self):
        report = check("{+After 3 weeks,+} deep work dies in fragments.")
        self.assertEqual(report.numbers, [(1, "After 3 weeks,")])
        self.assertFalse(report.ready)


class CliTest(unittest.TestCase):
    def test_exit_codes(self):
        with tempfile.TemporaryDirectory() as d:
            draft = Path(d)
            self.assertEqual(run_cli(draft, "Deep work dies in fragments.\n")[0], 0)
            self.assertEqual(run_cli(draft, "{+Truly,+} deep work dies in fragments.\n")[0], 0)
            self.assertEqual(run_cli(draft, "Deep work truly dies in tiny fragments.\n")[0], 1)
            self.assertEqual(run_cli(draft, "[ASK: when?]\n")[0], 1)
            self.assertEqual(cw.main([str(draft / "missing.md")]), 2)

    def test_answers_count_as_the_writers_words(self):
        with tempfile.TemporaryDirectory() as d:
            draft = Path(d)
            post = "Deep work dies in fragments. The cost is attention.\n"
            self.assertEqual(run_cli(draft, post)[0], 1)
            self.assertEqual(run_cli(draft, post, answers="the cost is attention\n")[0], 0)

    def test_report_lists_added_words(self):
        with tempfile.TemporaryDirectory() as d:
            code, out = run_cli(Path(d), "{+Here is the point.+}\nDeep work dies in fragments.\n")
            self.assertEqual(code, 0)
            self.assertIn("Added by the coach (1):\n  line 1: Here is the point.", out)

    def test_REQ_001_check_never_touches_raw(self):
        with tempfile.TemporaryDirectory() as d:
            draft = Path(d)
            run_cli(draft, "{+So+} deep work dies in fragments.\n")
            self.assertEqual((draft / "raw.md").read_bytes(), RAW.encode("utf-8"))

    def test_needs_raw_text(self):
        with tempfile.TemporaryDirectory() as d:
            post = Path(d) / "post-x.md"
            post.write_text("anything\n", encoding="utf-8")
            self.assertEqual(cw.main([str(post)]), 2)


if __name__ == "__main__":
    unittest.main()
