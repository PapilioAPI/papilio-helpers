from collections.abc import Callable
from typing import NoReturn, TypeAlias

Error: TypeAlias = str | Exception | Callable[[], Exception]


def fail(error: Error | None, default: str) -> NoReturn:
    if error is None:
        raise ValueError(default)
    if isinstance(error, str):
        raise ValueError(error)
    if isinstance(error, Exception):
        raise error
    raise error()


def rejected(index: int, _row: object) -> ValueError:
    return ValueError(f"Item at index {index} did not satisfy the predicate")


def missing(index: int, _key: object) -> ValueError:
    return ValueError(f"No match for requested key at index {index}")
