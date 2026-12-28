from dataclasses import dataclass
from typing import Generic, TypeVar

_Row = TypeVar("_Row", covariant=True)
_Issue = TypeVar("_Issue", covariant=True)


@dataclass(frozen=True, slots=True)
class BatchResult(Generic[_Row, _Issue]):
    """Accepted items and errors, each in input order."""

    items: tuple[_Row, ...]
    errors: tuple[_Issue, ...]
