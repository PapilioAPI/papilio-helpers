from collections.abc import Callable, Generator, Hashable, Iterable
from itertools import filterfalse
from typing import TypeVar

T = TypeVar("T")


def unique(
    source: Iterable[T], /, *, key: Callable[[T], Hashable] | None = None
) -> Generator[T, None, None]:
    """Yield the first item for each distinct hashable value or key."""
    seen: set[object] = set()
    if key is None:
        for item in filterfalse(seen.__contains__, source):
            seen.add(item)
            yield item
        return

    for item in source:
        value = key(item)
        if value not in seen:
            seen.add(value)
            yield item
