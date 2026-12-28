from collections.abc import Generator
from itertools import count
from typing import assert_type

import pytest

from papilio_helpers import seq


def test_chunk_keeps_incomplete_tail() -> None:
    assert list(seq.chunk(range(5), 2)) == [(0, 1), (2, 3), (4,)]
    assert list(seq.chunk(range(0), 2)) == []
    assert seq.iter(range(4)).chunk(2).to_tuple() == ((0, 1), (2, 3))


@pytest.mark.parametrize(
    ("size", "expected"),
    [
        (1, [(0,), (1,), (2,), (3,)]),
        (2, [(0, 1), (1, 2), (2, 3)]),
        (3, [(0, 1, 2), (1, 2, 3)]),
        (4, [(0, 1, 2, 3)]),
        (5, []),
    ],
)
def test_complete_windows(size: int, expected: list[tuple[int, ...]]) -> None:
    assert list(seq.windowed(range(4), size)) == expected
    windows = seq.iter(range(4)).windowed(size)
    assert_type(windows, seq.Seq[tuple[int, ...]])
    assert windows.to_list() == expected
    assert windows.to_list() == expected


@pytest.mark.parametrize("size", [0, -1])
def test_bad_size_fails_before_reading_input(size: int) -> None:
    source = count()
    pipeline = seq.iter(source)
    with pytest.raises(ValueError, match="chunk size must be positive"):
        seq.chunk(source, size)
    with pytest.raises(ValueError, match="chunk size must be positive"):
        pipeline.chunk(size)
    with pytest.raises(ValueError, match="window size must be positive"):
        seq.windowed(source, size)
    with pytest.raises(ValueError, match="window size must be positive"):
        pipeline.windowed(size)
    assert next(source) == 0


def test_windowed_reads_only_the_requested_prefix() -> None:
    source = count()
    windows = seq.iter(source).windowed(3)
    assert windows.take(2).to_list() == [(0, 1, 2), (1, 2, 3)]
    assert next(source) == 4


def test_chunk_does_not_read_or_close_the_next_batch() -> None:
    def source() -> Generator[int, None, None]:
        yield 1
        yield 2
        raise RuntimeError("next batch")

    items = source()
    assert seq.iter(items).chunk(2).first() == (1, 2)
    with pytest.raises(RuntimeError, match="next batch"):
        next(items)
