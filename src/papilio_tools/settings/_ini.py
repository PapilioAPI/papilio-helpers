from configparser import ConfigParser
from pathlib import Path


def read_ini(path: Path) -> dict[str, object]:
    parser = ConfigParser(interpolation=None)
    parser.read(path, encoding="utf-8")
    defaults = parser.defaults()
    values: dict[str, object] = dict(defaults)
    values.update((name, dict(parser[name])) for name in parser.sections())
    return values
