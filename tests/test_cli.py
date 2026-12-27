import contextlib
import io
import tempfile
import unittest
from pathlib import Path

from tasklist.cli import main


class CliTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.folder = Path(folder.name)

    def run_it(self, *args):
        """The exit code, and what was printed to the output and to the errors."""
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = main(list(args), folder=self.folder)
        return code, out.getvalue(), err.getvalue()

    def test_adds_marks_removes_and_lists(self):
        self.assertEqual(self.run_it("add", "water", "the", "plants"), (0, "Added 1: water the plants\n", ""))
        self.run_it("add", "call the bank")
        self.assertEqual(self.run_it("done", "1"), (0, "Done: water the plants\n", ""))
        self.assertEqual(
            self.run_it("list")[1], "1 [x] water the plants\n2 [ ] call the bank\n\n1 of 2 open\n"
        )
        self.assertEqual(self.run_it("remove", "1"), (0, "Removed: water the plants\n", ""))
        self.assertEqual((self.folder / "tasks.txt").read_text(encoding="utf-8"), "[ ] call the bank\n")

    def test_uses_the_file_and_the_aliases_of_the_settings(self):
        text = "[tasklist]\nfile = work.txt\n[aliases]\na = add\n"
        (self.folder / "tasklist.ini").write_text(text, encoding="utf-8")
        self.run_it("a", "one")
        self.assertTrue((self.folder / "work.txt").exists())

    def test_ends_with_2_when_the_command_is_typed_wrong(self):
        for args in [("fly",), ("add",), ("done", "first"), ("--loud", "list"), ("--color", "blue", "list")]:
            with self.subTest(args=args):
                code, out, err = self.run_it(*args)
                self.assertEqual((code, out), (2, ""))
                self.assertRegex(err, r"^tasklist: .+\n\nUsage: tasklist")

    def test_shows_the_help(self):
        self.assertRegex(self.run_it("--help")[1], r"^Usage: tasklist")


if __name__ == "__main__":
    unittest.main()
