from collections import deque
from collections.abc import Iterable
from itertools import count as counter
from typing import TypeVar

T = TypeVar("T")
U = TypeVar("U")


def last(source: Iterable[T], default: U, /) -> T | U:
    tail = deque(source, maxlen=1)
    return tail[0] if tail else default


def count(source: Iterable[object], /) -> int:
    # Drain in C without keeping rows. Reading the source first prevents
    # zip from incrementing the counter once more at end of input.
    positions = counter()
    pairs = zip(source, positions)
    deque(pairs, maxlen=0)
    return next(positions)
