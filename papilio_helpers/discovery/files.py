from errno import EISDIR
from itertools import chain
from pathlib import Path
from stat import S_ISDIR, S_ISREG
from types import ModuleType
from typing import overload

from ._paths import directory, list_files, named_files, unique_paths
from .modules import module_names


def from_file(file: str | Path, /) -> Path:
    """Return the absolute path of an existing regular file."""
    path = Path(file).absolute()
    mode = path.stat().st_mode
    if S_ISDIR(mode):
        raise IsADirectoryError(EISDIR, "Expected a file", str(path))
    if not S_ISREG(mode):
        raise ValueError(f"Expected a regular file: {path}")
    return path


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

    return list_files(path, recursive=recursive)


def find_named(*roots: str | Path, filename: str, recursive: bool = True) -> list[Path]:
    """Find a literal filename in root order, keeping the first path to each file."""
    if Path(filename).name != filename or filename in {"", ".."}:
        raise ValueError(f"Expected a filename: {filename!r}")

    # Resolve aliases across roots only after ordering each root separately.
    matches = (named_files(root, filename, recursive=recursive) for root in roots)
    return unique_paths(chain.from_iterable(matches))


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
