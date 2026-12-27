import unittest

from tasklist.render import render, use_color
from tasklist.store import Task


class RenderTest(unittest.TestCase):
    def test_numbers_the_tasks_and_counts_the_open_ones(self):
        tasks = [Task("one"), Task("two", done=True)]
        self.assertEqual(render(tasks, color=False), "1 [ ] one\n2 [x] two\n\n1 of 2 open")

    def test_shows_a_done_task_in_gray(self):
        self.assertIn("\033[90m1 [x] one\033[0m", render([Task("one", done=True)], color=True))

    def test_says_when_there_is_nothing(self):
        self.assertEqual(render([], color=True), "Nothing to do.")

    def test_auto_uses_color_only_at_a_terminal(self):
        self.assertTrue(use_color("auto", is_terminal=True))
        self.assertFalse(use_color("auto", is_terminal=False))
        self.assertTrue(use_color("always", is_terminal=False))
        self.assertFalse(use_color("never", is_terminal=True))


if __name__ == "__main__":
    unittest.main()
