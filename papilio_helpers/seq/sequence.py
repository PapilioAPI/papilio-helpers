from __future__ import annotations

import builtins
from collections.abc import Callable, Hashable, Iterable, Iterator
from functools import reduce
from itertools import (
    accumulate,
    chain,
    dropwhile,
    filterfalse,
    islice,
    takewhile,
)
from typing import Generic, TypeGuard, TypeVar, overload

from .._internal._batch import batched
from ._batch import check_chunk_size, window_start
from ._consume import count as count_items
from ._consume import last as last_item
from ._distinct import unique

T = TypeVar("T", covariant=True)
U = TypeVar("U")


def _present(item: U | None, /) -> TypeGuard[U]:
    return item is not None


class Seq(Generic[T]):
    """A lazy pipeline. Use seq.iter() to start with an ordinary iterable."""

    __slots__ = ("_start",)

    def __init__(self, start: Callable[[], Iterator[T]], /) -> None:
        self._start = start

    def __iter__(self) -> Iterator[T]:
        return self._start()

    def map(self, fn: Callable[[T], U], /) -> Seq[U]:
        """Apply fn only as each output is requested."""
        return Seq(lambda: map(fn, self))

    @overload
    def filter(self, fn: Callable[[T], TypeGuard[U]], /) -> Seq[U]: ...

    @overload
    def filter(self, fn: Callable[[T], object], /) -> Seq[T]: ...

    def filter(self, fn: Callable[[T], object], /) -> Seq[object]:
        """Keep matching items, narrowing the result for type guards."""
        return Seq(lambda: filter(fn, self))

    def reject(self, fn: Callable[[T], object], /) -> Seq[T]:
        """Keep items for which fn returns a falsey value."""
        return Seq(lambda: filterfalse(fn, self))

    def compact(self: Seq[U | None]) -> Seq[U]:
        """Discard None without dropping falsey values."""
        return self.filter(_present)

    def flat_map(self, fn: Callable[[T], Iterable[U]], /) -> Seq[U]:
        """Visit each mapped iterable fully before reading the next input."""

        def start() -> Iterator[U]:
            batches = map(fn, self)
            return chain.from_iterable(batches)

        return Seq(start)

    def flatten(self: Seq[Iterable[U]]) -> Seq[U]:
        """Remove one level of nesting, skipping empty iterables."""
        return Seq(lambda: chain.from_iterable(self))

    def concat(self, *sources: Iterable[T]) -> Seq[T]:
        """Read this sequence first, then each source in argument order."""
        return Seq(lambda: chain(self, *sources))

    def zip(self, other: Iterable[U], /, *, strict: bool = False) -> Seq[tuple[T, U]]:
        """Pair items lazily. Strict mode raises on unequal lengths."""
        return Seq(lambda: zip(self, other, strict=strict))

    def enumerate(self, start: int = 0) -> Seq[tuple[int, T]]:
        """Number items starting at start on each traversal."""
        return Seq(lambda: enumerate(self, start))

    def take(self, count: int, /) -> Seq[T]:
        """Read at most count items without probing the next one."""
        if count < 0:
            raise ValueError("take count must be nonnegative")
        return Seq(lambda: islice(self, count))

    def skip(self, count: int, /) -> Seq[T]:
        """Discard the first count items when iteration starts."""
        if count < 0:
            raise ValueError("skip count must be nonnegative")
        return Seq(lambda: islice(self, count, None))

    def take_while(self, fn: Callable[[T], object], /) -> Seq[T]:
        """Stop after consuming the first item that fails the predicate."""
        return Seq(lambda: takewhile(fn, self))

    def skip_while(self, fn: Callable[[T], object], /) -> Seq[T]:
        """Keep the first item that fails the predicate and all later items."""
        return Seq(lambda: dropwhile(fn, self))

    def chunk(self, size: int, /) -> Seq[tuple[T, ...]]:
        """Group consecutive items, keeping any short final group."""
        check_chunk_size(size)
        return Seq(lambda: batched(self, size))

    def windowed(self, size: int, /) -> Seq[tuple[T, ...]]:
        """Slide one item at a time and emit only full windows."""
        start = window_start(self, size)
        return Seq(start)

    def unique(self, *, key: Callable[[T], Hashable] | None = None) -> Seq[T]:
        """Keep the first occurrence of each value or key per traversal."""
        return Seq(lambda: unique(self, key=key))

    def scan(self, fn: Callable[[T, T], T], /) -> Seq[T]:
        """Yield running reductions, starting with the first item."""
        return Seq(lambda: accumulate(self, fn))

    @overload
    def first(self) -> T | None: ...

    @overload
    def first(self, default: U) -> T | U: ...

    def first(self, default: U | None = None) -> T | U | None:
        """Read one item, using default only when the source is empty."""
        items = builtins.iter(self)
        return next(items, default)

    @overload
    def last(self) -> T | None: ...

    @overload
    def last(self, default: U) -> T | U: ...

    def last(self, default: U | None = None) -> T | U | None:
        """Exhaust the input and retain just the last item, or default if empty."""
        return last_item(self, default)

    def any(self) -> bool:
        """Stop at the first truthy value. Empty inputs return False."""
        return any(self)

    def all(self) -> bool:
        """Stop at the first falsey value. Empty inputs return True."""
        return all(self)

    def count(self) -> int:
        """Consume and count the remaining items without collecting them."""
        return count_items(self)

    def reduce(self, fn: Callable[[U, T], U], initial: U, /) -> U:
        """Fold from left to right, returning initial for an empty input."""
        return reduce(fn, self, initial)

    def to_list(self) -> list[T]:
        """Collect the remaining items in source order."""
        return list(self)

    def to_tuple(self) -> tuple[T, ...]:
        """Collect the remaining items as an immutable sequence."""
        return tuple(self)


def iter(source: Iterable[T], /) -> Seq[T]:
    """Build a lazy pipeline with the same replayability as source."""
    return Seq(lambda: builtins.iter(source))
