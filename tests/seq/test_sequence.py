from collections.abc import Generator
from itertools import count
from operator import add
from typing import TypeGuard, assert_type

import pytest

from papilio_helpers import seq


def test_pipeline_is_lazy_and_does_not_read_past_take() -> None:
    seen: list[int] = []

    def source() -> Generator[int, None, None]:
        for item in count():
            seen.append(item)
            yield item

    stream = source()
    rows = seq.iter(stream)
    ready = rows.filter(lambda row: row % 2 == 0)
    batches = ready.map(str).take(3).chunk(2)
    assert seen == []
    assert batches.to_list() == [("0", "2"), ("4",)]
    assert seen == [0, 1, 2, 3, 4]
    assert next(stream) == 5


def test_one_shot_source_resumes_where_it_stopped() -> None:
    stream = iter([1, 2])
    once = seq.iter(stream)
    assert once.first() == 1
    assert once.to_list() == [2]
    assert once.to_list() == []


def test_transformations_preserve_types_and_falsey_values() -> None:
    values: list[int | str | None] = [None, 0, "a", 3, ""]
    compact = seq.iter(values).compact()
    assert_type(compact, seq.Seq[int | str])
    assert compact.to_tuple() == (0, "a", 3, "")

    def is_int(value: int | str) -> TypeGuard[int]:
        return isinstance(value, int)

    filtered = compact.filter(is_int)
    assert_type(filtered, seq.Seq[int])
    assert filtered.map(str).to_list() == ["0", "3"]


def test_flat_map_and_flatten_keep_source_order() -> None:
    nested = seq.iter([0, 3]).flat_map(lambda value: (value, -value))
    assert nested.to_list() == [0, 0, 3, -3]
    assert seq.iter([[1], [], [2, 3]]).flatten().to_list() == [1, 2, 3]


def test_iterable_composition_uses_python_boundaries() -> None:
    values = seq.iter(range(6)).skip(1).skip_while(lambda value: value < 2)
    limit = values.take_while(lambda value: value < 5)
    joined = limit.reject(lambda value: value == 3).concat([8])
    assert joined.scan(add).to_list() == [2, 6, 14]
    assert joined.enumerate(10).to_list() == [(10, 2), (11, 4), (12, 8)]


def test_zip_stops_at_the_shorter_input() -> None:
    joined = seq.iter([2, 4, 8])
    assert joined.zip("xy").to_list() == [(2, "x"), (4, "y")]


def test_zero_take_leaves_stream_untouched() -> None:
    source = iter([1])
    assert seq.iter(source).take(0).to_list() == []
    assert next(source) == 1


def test_negative_slice_fails_at_construction() -> None:
    values = seq.iter(range(3))
    with pytest.raises(ValueError, match="nonnegative"):
        values.take(-1)
    with pytest.raises(ValueError, match="nonnegative"):
        values.skip(-1)


def test_merge_sorted_preserves_duplicates_and_tie_order() -> None:
    left = [(1, "a"), (2, "b"), (2, "c")]
    right = [(1, "d"), (2, "e")]
    merged = seq.merge_sorted(left, right, key=lambda row: row[0])
    assert list(merged) == [(1, "a"), (1, "d"), (2, "b"), (2, "c"), (2, "e")]


def test_merge_sorted_in_reverse() -> None:
    descending = seq.merge_sorted([5, 1], [4, 1], reverse=True)
    assert list(descending) == [5, 4, 1, 1]


def test_merge_sorted_streams_an_infinite_prefix() -> None:
    infinite = seq.merge_sorted(count(0, 2), count(1, 2))
    assert seq.iter(infinite).take(5).to_list() == [0, 1, 2, 3, 4]


def test_factory_starts_only_when_iteration_begins() -> None:
    starts: list[int] = []

    def start() -> Generator[int, None, None]:
        starts.append(1)
        yield from range(4)

    values = seq.Seq(start).chunk(2)
    assert not starts
    assert values.first() == (0, 1)
    assert values.to_list() == [(0, 1), (2, 3)]
    assert len(starts) == 2


def test_zip_strict_fails_during_consumption() -> None:
    pairs = seq.iter([1, 2]).zip("a", strict=True)
    stream = iter(pairs)
    assert next(stream) == (1, "a")
    with pytest.raises(ValueError):
        next(stream)
