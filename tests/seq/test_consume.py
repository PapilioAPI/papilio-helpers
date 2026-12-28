from itertools import count
from operator import add
from typing import assert_type

import pytest

from papilio_helpers import seq


def test_truth_checks_stop_at_the_decisive_item() -> None:
    source = iter([0, 1, 0, 2])
    assert seq.iter(source).any()
    assert not seq.iter(source).all()
    assert next(source) == 2


def test_empty_defaults() -> None:
    values = seq.iter(range(0))
    assert values.first() is None
    assert values.first(default=0) == 0
    assert values.last(default="missing") == "missing"


def test_falsey_endpoints_are_present() -> None:
    assert seq.iter([0, 1]).first(default=2) == 0
    assert seq.iter([1, 0]).last(default=2) == 0


def test_defaults_apply_only_to_empty_inputs() -> None:
    rows: list[int | None] = [None, 0, None]
    values = seq.iter(rows)
    assert values.first(default=4) is None
    assert values.last(default=4) is None
    assert_type(values.first(default="empty"), int | None | str)
    assert_type(values.last(), int | None)


def test_empty_truth_and_reduction() -> None:
    empty = seq.iter(range(0))
    assert not empty.any()
    assert empty.all()
    assert empty.scan(add).to_list() == []
    assert empty.reduce(add, 42) == 42


def test_count_stops_at_the_pipeline_limit() -> None:
    assert seq.iter(count()).take(10).count() == 10


def test_count_consumes_each_element_once() -> None:
    source = iter(range(8))
    values = seq.iter(source).take(3)
    assert values.count() == 3
    assert next(source) == 3
    assert values.count() == 3
    assert values.count() == 1
    assert values.count() == 0


def test_count_runs_callbacks_and_propagates_failures() -> None:
    def fail(value: int) -> int:
        raise ValueError(f"invalid item {value}")

    with pytest.raises(ValueError, match="invalid item 0"):
        seq.iter(range(3)).map(fail).count()
