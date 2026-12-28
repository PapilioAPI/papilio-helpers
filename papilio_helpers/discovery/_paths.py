import os
from collections.abc import Iterable
from errno import ENOTDIR
from pathlib import Path
from stat import S_ISDIR


def directory(path: str | Path) -> Path:
    root = Path(path).absolute()
    if not S_ISDIR(root.stat().st_mode):
        raise NotADirectoryError(ENOTDIR, "Expected a directory", str(root))
    return root


def list_files(path: str | Path, *, recursive: bool) -> list[Path]:
    root = directory(path)
    entries = root.rglob("*") if recursive else root.iterdir()
    return sorted(entry for entry in entries if entry.is_file())


def named_files(path: str | Path, filename: str, *, recursive: bool) -> list[Path]:
    root = directory(path)
    if not recursive:
        # Keep exact spelling even on case-insensitive filesystems.
        with os.scandir(root) as entries:
            found = any(entry.name == filename for entry in entries)
        candidate = root / filename
        return [candidate] if found and candidate.is_file() else []

    # Only materialize matching paths. walk skips directory symlinks.
    matches: list[Path] = []
    for parent, _, names in os.walk(root):
        if filename not in names:
            continue
        candidate = Path(parent, filename)
        if candidate.is_file():
            matches.append(candidate)
    matches.sort()
    return matches


def unique_paths(paths: Iterable[Path]) -> list[Path]:
    """Keep the first spelling of each target in selection order."""
    matches: dict[Path, Path] = {}
    for path in paths:
        absolute = path.absolute()
        matches.setdefault(absolute.resolve(), absolute)
    return list(matches.values())
