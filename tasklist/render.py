"""How the list looks in a terminal."""

from typing import List

from tasklist.store import Task

GRAY = "\033[90m"
RESET = "\033[0m"


def use_color(setting: str, is_terminal: bool) -> bool:
    """Whether to print in color: `auto` does it only for a person at a terminal."""
    return setting == "always" or (setting == "auto" and is_terminal)


def render(tasks: List[Task], color: bool) -> str:
    """The numbered list, a done task in gray, and how many are open."""
    if not tasks:
        return "Nothing to do."
    width = len(str(len(tasks)))
    lines = []
    for number, task in enumerate(tasks, start=1):
        line = f"{number:>{width}} {task.line()}"
        lines.append(f"{GRAY}{line}{RESET}" if color and task.done else line)
    left = sum(not task.done for task in tasks)
    return "\n".join([*lines, "", f"{left} of {len(tasks)} open"])
