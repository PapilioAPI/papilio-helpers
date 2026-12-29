import pytest

from papilio_helpers import mapper

pytest.importorskip("pydantic")
from pydantic import BaseModel, Field, RootModel, ValidationError


def test_pydantic_uses_native_field_validation_and_defaults() -> None:
    class User(BaseModel):
        id: int = Field(alias="userId", gt=0)
        active: bool = True

    convert = mapper.to(User)
    assert convert({"id": 7}).model_dump(by_alias=True) == {"userId": 7, "active": True}
    with pytest.raises(ValidationError, match="greater than 0"):
        convert({"id": 0})


def test_pydantic_root_model_reads_the_root_value() -> None:
    convert_root = mapper.to(RootModel[list[int]])
    assert convert_root({"root": [7]}).root == [7]
