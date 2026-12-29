import pytest

from papilio_helpers import mapper

pytest.importorskip("typing_extensions")
from typing_extensions import NotRequired, TypedDict


class Label(TypedDict):
    name: str
    active: NotRequired[bool]


def test_extension_typed_dict_keeps_absence_distinct_from_false() -> None:
    convert = mapper.to(Label)
    assert convert({"name": "a", "ignored": 1}) == {"name": "a"}
    assert convert({"name": "b", "active": False}) == {"name": "b", "active": False}
    with pytest.raises(KeyError, match="name"):
        convert({})
