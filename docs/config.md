# Settings

`tasklist.ini` in the folder of the list changes how the command works. Without the file, every setting has its default.

```ini
[tasklist]
# The file of the list.
file = tasks.txt
# When to use color: auto (only at a terminal), always or never.
color = auto

[aliases]
# Other names for the commands.
a = add
ls = list
```

A setting that is not in this list is refused, so that a typing mistake is seen.
