"""The settings: `tasklist.ini` beside the list, or the defaults when there is no such file."""

import configparser
from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict

SECTION = "tasklist"
COLORS = ("auto", "always", "never")


class ConfigError(Exception):
    """The settings cannot be used. The message is for the person who wrote them."""


@dataclass
class Config:
    file: str = "tasks.txt"
    color: str = "auto"
    aliases: Dict[str, str] = field(default_factory=dict)


def load_config(path: Path) -> Config:
    """Reads the settings; the defaults when the file is not there."""
    if not path.exists():
        return Config()
    parser = configparser.ConfigParser()
    try:
        parser.read_string(path.read_text(encoding="utf-8"), source=path.name)
    except configparser.Error as error:
        raise ConfigError(f"{path.name} cannot be read: {error}") from error
    if not parser.sections() and not parser.defaults():
        return Config()
    if not parser.has_section(SECTION):
        raise ConfigError(f"{path.name} has no [{SECTION}] section")

    settings = Config(aliases=dict(parser["aliases"]) if parser.has_section("aliases") else {})
    for name, value in parser[SECTION].items():
        if name == "file":
            settings.file = value
        elif name == "color":
            if value not in COLORS:
                raise ConfigError(f"color is one of {', '.join(COLORS)}, not {value}")
            settings.color = value
        else:
            raise ConfigError(f"{path.name} has an unknown setting: {name}")
    return settings
