from collections.abc import Iterable
from importlib import import_module as load_module
from pkgutil import iter_modules, walk_packages
from types import ModuleType


def load_modules(*names: str) -> list[ModuleType]:
    """Load each dotted module name once, in first-seen order."""
    return [load_module(name) for name in dict.fromkeys(names)]


def module_names(package: ModuleType, *, recursive: bool) -> list[str]:
    """Include the package itself before its sorted submodule names."""
    paths: Iterable[str] | None = getattr(package, "__path__", None)
    if paths is None:
        return [package.__name__]

    scan = walk_packages if recursive else iter_modules
    prefix = f"{package.__name__}."
    names = sorted(entry.name for entry in scan(paths, prefix))
    return [package.__name__, *names]
