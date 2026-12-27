import tempfile
import unittest
from pathlib import Path

from tasklist.store import StoreError, Task, parse, read, write


class StoreTest(unittest.TestCase):
    def test_reads_open_and_done_tasks_and_leaves_out_empty_lines(self):
        self.assertEqual(parse("[ ] one\n\n[x] two\n"), [Task("one"), Task("two", done=True)])

    def test_refuses_a_line_that_is_no_task(self):
        with self.assertRaisesRegex(StoreError, "line 2 is no task: two"):
            parse("[ ] one\ntwo\n")

    def test_writes_what_it_reads(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "tasks.txt"
            self.assertEqual(read(path), [])
            tasks = [Task("one"), Task("zwei äöü", done=True)]
            write(path, tasks)
            self.assertEqual(read(path), tasks)
            self.assertEqual([file.name for file in Path(folder).iterdir()], ["tasks.txt"])


if __name__ == "__main__":
    unittest.main()
