# practice-tasklist

**This is a practice project of [GitRanks](https://gitranks.com). It is used to try GitRanks Contribute, and its
issues are real but small.** Most pull requests are closed after two days so that the next person can work on the same
issue. The issues labeled `example` are for this project's own example pull requests: please take one of another
practice project.

A to-do list in a plain text file, for one folder.

```
$ python3 -m tasklist add water the plants
Added 1: water the plants
$ python3 -m tasklist add call the bank
Added 2: call the bank
$ python3 -m tasklist done 1
Done: water the plants
$ python3 -m tasklist list
1 [x] water the plants
2 [ ] call the bank

1 of 2 open
```

## Use

It needs Python 3.9 or newer and nothing else. It is not on PyPI: clone it, and run it as above or install it with
`python3 -m pip install .`, which adds the command `tasklist`.

| Command | What it does |
| --- | --- |
| `add TEXT` | Adds a task to the end of the list |
| `list` | Shows the list with its numbers |
| `done NUMBER` | Marks a task as done |
| `remove NUMBER` | Takes a task off the list |

The list is `tasks.txt`, one task a line, so any editor can change it too. The exit code is 0, or 2 when something is
wrong. The name of the file, the colors and other names for the commands are settings: see
[the settings](docs/configuration.md).

## Work on it

`python3 -m unittest discover -s tests` runs the tests. See [CONTRIBUTING.md](CONTRIBUTING.md) before you open a pull
request.

## License

MIT
