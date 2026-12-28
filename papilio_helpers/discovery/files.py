from pathlib import Path
from types import ModuleType
from typing import overload

from ._paths import directory, entries_in, unique_paths
from .modules import module_names


@overload
def from_path(path: str | Path, /, *, recursive: bool = True) -> list[Path]: ...


@overload
def from_path(path: ModuleType, /, *, recursive: bool = True) -> list[str]: ...


def from_path(
    path: str | Path | ModuleType, /, *, recursive: bool = True
) -> list[Path] | list[str]:
    """Return file paths from a directory or module names from a Python package."""
    if isinstance(path, ModuleType):
        return module_names(path, recursive=recursive)

    entries = entries_in(path, recursive=recursive)
    return sorted(entry for entry in entries if entry.is_file())


def find_named(*roots: str | Path, filename: str, recursive: bool = True) -> list[Path]:
    """Find a literal filename in root order, keeping the first path to each file."""
    if Path(filename).name != filename or filename in {"", ".."}:
        raise ValueError(f"Expected a filename: {filename!r}")

    files: list[Path] = []
    for root in roots:
        entries = entries_in(root, recursive=recursive)
        ordered = sorted(
            (entry for entry in entries if entry.name == filename and entry.is_file())
        )
        files.extend(ordered)
    return unique_paths(files)


def find_relative(*roots: str | Path, path: str | Path) -> list[Path]:
    """Find one relative file under each root, in root order."""
    relative = Path(path)
    if not relative.parts or relative.anchor or ".." in relative.parts:
        raise ValueError(f"Expected a relative file path: {path!r}")

    candidates = (directory(root) / relative for root in roots)
    return unique_paths(file for file in candidates if file.is_file())


def merge_paths(*paths: Path) -> list[Path]:
    """Combine paths in order, preserving the first spelling of each target."""
    return unique_paths(paths)
