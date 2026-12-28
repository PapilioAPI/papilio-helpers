from itertools import count
from operator import itemgetter

import pytest

from papilio_helpers import seq


def test_unique_keeps_first_match_and_key_order() -> None:
    rows = [[1], [1, 2], [2], [1], [3, 4]]
    assert list(seq.unique(rows, key=len)) == [[1], [1, 2]]
    assert seq.iter(rows).unique(key=len).to_list() == [[1], [1, 2]]
    with pytest.raises(TypeError, match="unhashable"):
        list(seq.unique(rows))


def test_unique_tracks_keys_separately_for_each_iteration() -> None:
    values = seq.iter([1, 1, 2, 1]).unique()
    left, right = iter(values), iter(values)
    assert next(left) == next(right) == 1
    assert list(left) == list(right) == [2]
    assert values.to_list() == [1, 2]


def test_unique_evaluates_key_once_per_consumed_item() -> None:
    seen: list[int] = []

    def key(item: int) -> int:
        seen.append(item)
        return item // 2

    values = seq.iter(count()).unique(key=key)
    assert not seen
    assert values.take(3).to_list() == [0, 2, 4]
    assert seen == [0, 1, 2, 3, 4]


def test_unique_does_not_sort_or_reject_falsey_values() -> None:
    values = [3, 0, None, 3, None, 1, 0]
    assert list(seq.unique(values)) == [3, 0, None, 1]


def test_unique_propagates_key_errors() -> None:
    rows = [{"id": 1}, {}]
    items = seq.unique(rows, key=itemgetter("id"))
    assert next(items) == {"id": 1}
    with pytest.raises(KeyError):
        next(items)
