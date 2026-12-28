import sys
from collections import deque
from collections.abc import Callable, Generator, Iterable, Iterator
from itertools import islice, pairwise
from typing import TypeVar

T = TypeVar("T")

if sys.version_info >= (3, 12):
    from itertools import batched as batched
else:

    def batched(
        source: Iterable[T], size: int, /
    ) -> Generator[tuple[T, ...], None, None]:
        items = iter(source)
        while True:
            part = islice(items, size)
            batch = tuple(part)
            if not batch:
                return
            yield batch


def check_chunk_size(size: int, /) -> None:
    if size < 1:
        raise ValueError("chunk size must be positive")


def chunk(source: Iterable[T], size: int, /) -> Iterator[tuple[T, ...]]:
    """Yield groups of up to size items, including an incomplete final group."""
    check_chunk_size(size)
    return batched(source, size)


def _windows(source: Iterable[T], size: int, /) -> Generator[tuple[T, ...], None, None]:
    items = iter(source)
    initial = islice(items, size)
    window = deque(initial, maxlen=size)
    if len(window) < size:
        return
    yield tuple(window)
    for item in items:
        window.append(item)
        yield tuple(window)


def window_start(
    source: Iterable[T], size: int, /
) -> Callable[[], Iterator[tuple[T, ...]]]:
    """Choose the kernel once, leaving the source untouched until iteration."""
    if size < 1:
        raise ValueError("window size must be positive")
    if size == 1:
        return lambda: zip(source)
    if size == 2:
        return lambda: pairwise(source)
    return lambda: _windows(source, size)


def windowed(source: Iterable[T], size: int, /) -> Iterator[tuple[T, ...]]:
    """Yield only complete overlapping windows, advancing one item each time."""
    start = window_start(source, size)
    return start()
