"""The list on disk: one task a line, `[ ] text` when it is open and `[x] text` when it is done."""

from dataclasses import dataclass
from pathlib import Path
from typing import List

OPEN_MARK = "[ ] "
DONE_MARK = "[x] "


class StoreError(Exception):
    """The file is no task list. The message is for the person who owns it."""


@dataclass
class Task:
    text: str
    done: bool = False

    def line(self) -> str:
        return (DONE_MARK if self.done else OPEN_MARK) + self.text


def parse(text: str) -> List[Task]:
    """Reads the tasks of a file. Empty lines are left out; any other line that is no task is refused."""
    tasks = []
    for number, line in enumerate(text.splitlines(), start=1):
        if not line.strip():
            continue
        if line.startswith(OPEN_MARK):
            tasks.append(Task(line[len(OPEN_MARK):]))
        elif line.startswith(DONE_MARK):
            tasks.append(Task(line[len(DONE_MARK):], done=True))
        else:
            raise StoreError(f"line {number} is no task: {line}")
    return tasks


def read(path: Path) -> List[Task]:
    """The tasks of a file; none when it is not there yet."""
    return parse(path.read_text(encoding="utf-8")) if path.exists() else []


def write(path: Path, tasks: List[Task]) -> None:
    """Writes the whole list to a file beside it first, so a crash leaves the old list as it was."""
    beside = path.with_name(path.name + ".new")
    beside.write_text("".join(task.line() + "\n" for task in tasks), encoding="utf-8")
    beside.replace(path)
