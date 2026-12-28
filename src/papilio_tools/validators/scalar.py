import re
from collections.abc import Callable, Container, Sized
from typing import Protocol, Self, TypeVar

from ._errors import Error, fail

_Value = TypeVar("_Value")
_Sized = TypeVar("_Sized", bound=Sized)
_Text = TypeVar("_Text", bound=str)


class _Ordered(Protocol):
    def __le__(self, other: Self, /) -> bool: ...


_Comparable = TypeVar("_Comparable", bound=_Ordered)


def ensure(condition: bool, *, error: Error | None = None) -> None:
    """Raise if a condition is false."""
    if not condition:
        fail(error, "Condition was not satisfied")


def validate(
    value: _Value,
    predicate: Callable[[_Value], bool],
    *,
    error: Error | None = None,
) -> _Value:
    """Return value if the predicate accepts it."""
    if not predicate(value):
        fail(error, "Value did not satisfy the predicate")
    return value


def not_none(value: _Value | None, *, error: Error | None = None) -> _Value:
    """Return value unless it is None."""
    if value is None:
        fail(error, "Value must not be None")
    return value


def not_empty(value: _Sized, *, error: Error | None = None) -> _Sized:
    """Return a sized value with at least one element."""
    if len(value) == 0:
        fail(error, "Value must not be empty")
    return value


def not_blank(value: _Text, *, error: Error | None = None) -> _Text:
    """Return text containing at least one non-whitespace character."""
    if not value or value.isspace():
        fail(error, "Text must not be blank")
    return value


def in_range(
    value: _Comparable,
    minimum: _Comparable,
    maximum: _Comparable,
    *,
    error: Error | None = None,
) -> _Comparable:
    """Return value if it is between the inclusive bounds."""
    if not minimum <= value <= maximum:
        fail(error, "Value must be within the inclusive range")
    return value


def one_of(
    value: _Value,
    choices: Container[object],
    *,
    error: Error | None = None,
) -> _Value:
    """Return value if it is a member of choices."""
    if value not in choices:
        fail(error, "Value must be an allowed choice")
    return value


def matches(
    value: _Text,
    pattern: str | re.Pattern[str],
    *,
    error: Error | None = None,
) -> _Text:
    """Return text if the regex matches the entire value."""
    if re.fullmatch(pattern, value) is None:
        fail(error, "Text must fully match the pattern")
    return value
