from collections.abc import Callable
from sys import modules
from typing import TypeVar, cast

from ._fields import Target, constructor_target
from ._typed_dict import is_typed_dict, typed_dict_fields

T = TypeVar("T")


def _dictionary(values: dict[str, object]) -> dict[str, object]:
    # The mapper has already selected the fields into a fresh dictionary.
    return values


def _adapter(factory: Callable[..., object]) -> Target[object] | None:
    if factory is dict:
        return Target((), _dictionary, accepts_extra=True)
    if is_typed_dict(factory):
        fields = typed_dict_fields(factory)
        return Target(fields, _dictionary)

    # A model's own import has already loaded its library. Ordinary factories
    # should never trigger an import of either optional integration.
    if not isinstance(factory, type):
        return None
    if "pydantic.main" in modules:
        from pydantic import BaseModel

        if issubclass(factory, BaseModel):
            from ._pydantic import model_target

            return model_target(factory)
    if "msgspec" in modules:
        from msgspec import Struct

        if issubclass(factory, Struct):
            from ._msgspec import struct_target

            return struct_target(factory)
    return None


def target_for(factory: Callable[..., T]) -> Target[T]:
    target = _adapter(factory)
    if target is None:
        return constructor_target(factory)
    # Each adapter constructs the destination selected by the caller.
    return cast(Target[T], target)
