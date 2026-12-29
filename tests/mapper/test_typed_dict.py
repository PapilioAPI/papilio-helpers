from __future__ import annotations

from typing import TYPE_CHECKING, NotRequired, Required, TypedDict

import pytest

from papilio_helpers import mapper

if TYPE_CHECKING:
    from decimal import Decimal


class Base(TypedDict, total=False):
    id: Required[int]
    amount: Decimal


class Invoice(Base):
    note: NotRequired[str]
    paid: bool


def test_mapping_does_not_need_the_runtime_type_of_a_field() -> None:
    convert = mapper.to(Invoice)
    assert convert({"id": 0, "paid": False}) == {"id": 0, "paid": False}
    result = convert({"id": 1, "paid": True, "note": ""})
    assert result.get("note") == ""


def test_postponed_required_key_survives_inheritance() -> None:
    convert = mapper.to(Invoice)
    with pytest.raises(KeyError, match="id"):
        convert({"paid": False})
    with pytest.raises(KeyError, match="paid"):
        convert({"id": 1})
