from collections.abc import Iterable, Iterator
from errno import EISDIR, ENOTDIR
from pathlib import Path
from stat import S_ISDIR, S_ISREG


def from_file(file: str | Path, /) -> Path:
    """Return the absolute path of an existing regular file."""
    path = Path(file).absolute()
    mode = path.stat().st_mode
    if S_ISDIR(mode):
        path_text = str(path)
        raise IsADirectoryError(EISDIR, "Expected a file", path_text)
    if not S_ISREG(mode):
        raise ValueError(f"Expected a regular file: {path}")
    return path


def unique_paths(paths: Iterable[Path]) -> list[Path]:
    """Combine paths in order, preserving the first spelling of each target."""
    matches: dict[Path, Path] = {}
    for path in paths:
        absolute = path.absolute()
        resolved = absolute.resolve()
        matches.setdefault(resolved, absolute)
    values = matches.values()
    return list(values)


def entries_in(path: str | Path, *, recursive: bool) -> Iterator[Path]:
    root = directory(path)
    return root.rglob("*") if recursive else root.iterdir()


def directory(path: str | Path) -> Path:
    root = Path(path).absolute()
    if not S_ISDIR(root.stat().st_mode):
        root_text = str(root)
        raise NotADirectoryError(ENOTDIR, "Expected a directory", root_text)
    return root
