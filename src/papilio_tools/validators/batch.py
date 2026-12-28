from collections.abc import Callable, Hashable, Iterable
from typing import TypeVar, overload

from . import _errors, _matching
from .result import BatchResult

_Key = TypeVar("_Key", bound=Hashable)
_Row = TypeVar("_Row", covariant=True)
_Issue = TypeVar("_Issue", covariant=True)


@overload
def validate_each(
    rows: Iterable[_Row],
    predicate: Callable[[_Row], bool],
    *,
    error: None = None,
) -> BatchResult[_Row, ValueError]: ...


@overload
def validate_each(
    rows: Iterable[_Row],
    predicate: Callable[[_Row], bool],
    *,
    error: Callable[[int, _Row], _Issue],
) -> BatchResult[_Row, _Issue]: ...


def validate_each(
    rows: Iterable[_Row],
    predicate: Callable[[_Row], bool],
    *,
    error: Callable[[int, _Row], _Issue] | None = None,
) -> BatchResult[_Row, _Issue | ValueError]:
    """Check every row once and collect an error for each rejected position.

    An error factory receives the zero-based index and rejected row. Both
    accepted items and errors retain input order. Callback exceptions
    propagate rather than being collected.
    """
    reject = _errors.rejected if error is None else error
    items: list[_Row] = []
    errors: list[_Issue | ValueError] = []
    for index, row in enumerate(rows):
        if predicate(row):
            items.append(row)
        else:
            issue = reject(index, row)
            errors.append(issue)
    accepted = tuple(items)
    failures = tuple(errors)
    return BatchResult(accepted, failures)


@overload
def match_batch(
    requested: Iterable[_Key],
    rows: Iterable[_Row],
    *,
    key: Callable[[_Row], _Key],
    error: None = None,
    deduplicate: bool = True,
) -> BatchResult[_Row, ValueError]: ...


@overload
def match_batch(
    requested: Iterable[_Key],
    rows: Iterable[_Row],
    *,
    key: Callable[[_Row], _Key],
    error: Callable[[int, _Key], _Issue],
    deduplicate: bool = True,
) -> BatchResult[_Row, _Issue]: ...


def match_batch(
    requested: Iterable[_Key],
    rows: Iterable[_Row],
    *,
    key: Callable[[_Row], _Key],
    error: Callable[[int, _Key], _Issue] | None = None,
    deduplicate: bool = True,
) -> BatchResult[_Row, _Issue | ValueError]:
    """Match requested keys against rows and collect a result for each miss.

    Use the last row for duplicate row keys. With deduplication enabled, only
    the first position of a requested key counts. Missing keys never raise by
    themselves, even when none match. Callback exceptions propagate.
    """
    missing = _errors.missing if error is None else error
    by_key = {key(row): row for row in rows}
    return _matching.match(requested, by_key, missing, deduplicate=deduplicate)
