"""The command: `tasklist add`, `list`, `done`, `remove`."""

import sys
from pathlib import Path
from typing import List, Optional

from tasklist import VERSION
from tasklist.config import COLORS, Config, ConfigError, load_config
from tasklist.render import render, use_color
from tasklist.store import StoreError, Task, read, write

CONFIG = "tasklist.ini"

HELP = """Usage: tasklist [--color auto|always|never] <command>

  add TEXT       add a task to the end of the list
  list           show the list
  done TEXT      mark a task as done
  remove NUMBER  take a task off the list

  --color WHEN   use color: auto (the default), always or never
  --version      show the version
  --help         show this text

The list is tasks.txt in this folder. tasklist.ini changes that."""


class UsageError(Exception):
    """The command was typed wrong."""


def number_in(words: List[str]) -> int:
    if len(words) != 1 or not words[0].isdigit():
        raise UsageError("this command takes the number of a task")
    return int(words[0])


def run_command(name: str, words: List[str], path: Path, color: str) -> int:
    """Runs one command on the list and answers the exit code."""
    tasks = read(path)
    if name == "list":
        print(render(tasks, use_color(color, sys.stdout.isatty())))
        return 0
    if name == "add":
        text = " ".join(words).strip()
        if not text:
            raise UsageError("add takes the text of the task")
        tasks.append(Task(text))
        write(path, tasks)
        print(f"Added {len(tasks)}: {text}")
        return 0
    if name in ("done", "remove"):
        number = number_in(words)
        if not 1 <= number <= len(tasks):
            print(f"There is no task {number}")
            return 0
        task = tasks[number - 1]
        if name == "done":
            task.done = True
        else:
            del tasks[number - 1]
        write(path, tasks)
        print(f"{'Done' if name == 'done' else 'Removed'}: {task.text}")
        return 0
    raise UsageError(f"there is no command {name}")


def split_options(args: List[str], config: Config):
    """Takes the options off the front: the color to use, and the words that are left."""
    color = config.color
    rest = list(args)
    while rest and rest[0].startswith("--"):
        option = rest.pop(0)
        if option != "--color":
            raise UsageError(f"there is no option {option}")
        when = rest.pop(0) if rest else ""
        if when not in COLORS:
            raise UsageError(f"--color takes one of {', '.join(COLORS)}")
    return color, rest


def main(args: Optional[List[str]] = None, folder: Optional[Path] = None) -> int:
    args = sys.argv[1:] if args is None else args
    folder = folder or Path.cwd()
    if not args or args[0] == "--help":
        print(HELP)
        return 0
    if args[0] == "--version":
        print(VERSION)
        return 0
    try:
        config = load_config(folder / CONFIG)
        color, rest = split_options(args, config)
        if not rest:
            raise UsageError("a command is needed")
        name = config.aliases.get(rest[0], rest[0])
        return run_command(name, rest[1:], folder / config.file, color)
    except UsageError as error:
        print(f"tasklist: {error}\n\n{HELP}", file=sys.stderr)
        return 2
    except (ConfigError, StoreError) as error:
        print(f"tasklist: {error}", file=sys.stderr)
        return 2
