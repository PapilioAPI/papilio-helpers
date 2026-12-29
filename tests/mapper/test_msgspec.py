import pytest

from papilio_helpers import mapper

pytest.importorskip("msgspec")
import msgspec


def test_msgspec_uses_native_decode_names_and_validates_values() -> None:
    class User(msgspec.Struct, rename="camel"):
        user_id: int
        active: bool = True

    convert = mapper.to(User)
    assert convert({"user_id": 7}) == User(7)
    with pytest.raises(msgspec.ValidationError, match="Expected `int`"):
        convert({"user_id": "7"})
