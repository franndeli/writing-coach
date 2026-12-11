import io
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "skills" / "writing-coach" / "scripts"))
import check_x_length as cx  # noqa: E402


class CheckXLengthTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.post = Path(self.tmp.name) / "post-x.md"

    def tearDown(self):
        self.tmp.cleanup()

    def run_cli(self, data: bytes) -> tuple[int, str]:
        self.post.write_bytes(data)
        with redirect_stdout(io.StringIO()) as out, redirect_stderr(io.StringIO()):
            code = cx.main([str(self.post)])
        return code, out.getvalue()

    def test_post_of_280_characters_passes_and_281_fails(self):
        self.assertEqual(self.run_cli(("é" * 280).encode("utf-8"))[0], 0)
        code, out = self.run_cli(b"a" * 281)
        self.assertEqual(code, 1)
        self.assertIn("281 characters", out)

    def test_every_post_of_a_thread_is_checked(self):
        code, out = self.run_cli(b"short first post\n\n---\n\n" + b"b" * 300 + b"\n---\nshort third")
        self.assertEqual(code, 1)
        self.assertIn("post 2 has 300", out)
        self.assertNotIn("post 1", out)

    def test_numbers_are_not_checked(self):
        self.assertEqual(self.run_cli("15 comandos, 2,000 lines, 2.000 líneas".encode("utf-8"))[0], 0)

    def test_bad_input_is_an_error_not_a_crash(self):
        for data in (b"", b"  \n", b"\xff\xfe"):
            self.assertEqual(self.run_cli(data)[0], 2, data)
        with redirect_stderr(io.StringIO()):
            self.assertEqual(cx.main([self.tmp.name]), 2)


if __name__ == "__main__":
    unittest.main()
