"""Lazy operations on ordinary Python iterables."""

from heapq import merge as merge_sorted

from ._batch import chunk, windowed
from ._distinct import unique
from .sequence import Seq, iter

__all__ = ["Seq", "chunk", "iter", "merge_sorted", "unique", "windowed"]
