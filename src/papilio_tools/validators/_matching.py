from collections.abc import Callable, Hashable, Iterable
from typing import TypeVar

from .result import BatchResult

K = TypeVar("K", bound=Hashable)
T = TypeVar("T")
E = TypeVar("E")


def match(
    requested: Iterable[K],
    by_key: dict[K, T],
    missing: Callable[[int, K], E],
    *,
    deduplicate: bool,
) -> BatchResult[T, E]:
    items: list[T] = []
    errors: list[E] = []
    seen: set[K] | None = set() if deduplicate else None

    # Keep the original position even when duplicate requests are skipped.
    for index, key in enumerate(requested):
        if seen is not None:
            if key in seen:
                continue
            seen.add(key)
        if key in by_key:
            items.append(by_key[key])
        else:
            issue = missing(index, key)
            errors.append(issue)

    accepted = tuple(items)
    failures = tuple(errors)
    return BatchResult(accepted, failures)
