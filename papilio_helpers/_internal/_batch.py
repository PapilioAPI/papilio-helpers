"""Batch an iterable after the caller has checked its size."""

import sys

if sys.version_info >= (3, 12):
    from itertools import batched as batched
else:
    from collections.abc import Generator, Iterable
    from itertools import islice
    from typing import TypeVar

    T = TypeVar("T")

    def batched(
        source: Iterable[T], size: int, /
    ) -> Generator[tuple[T, ...], None, None]:
        items = iter(source)
        while batch := tuple(islice(items, size)):
            yield batch
