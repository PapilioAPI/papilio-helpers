import sys
from collections.abc import Callable
from typing import (
    ForwardRef,
    NotRequired,
    Required,
    get_origin,
    get_type_hints,
    is_typeddict,
)

from ._fields import Fields

if sys.version_info >= (3, 14):
    from annotationlib import Format, get_annotations


def is_typed_dict(factory: object) -> bool:
    if is_typeddict(factory):
        return True
    if "typing_extensions" in sys.modules:
        from typing_extensions import is_typeddict as is_extended

        return is_extended(factory)
    return False


def _annotations(factory: Callable[..., object]) -> dict[str, object]:
    if sys.version_info >= (3, 14):
        return get_annotations(factory, format=Format.FORWARDREF)
    return factory.__annotations__


def _required(hint: object, default: bool) -> bool:
    # Preserve the outer qualifier when its value type is unavailable at runtime.
    if isinstance(hint, ForwardRef):
        qualifier, bracket, _ = hint.__forward_arg__.partition("[")
        marker = qualifier.strip().rsplit(".", 1)[-1]
        if bracket and marker in ("Required", "NotRequired"):
            return marker == "Required"
    origin = get_origin(hint)
    if origin is Required or origin is NotRequired:
        return origin is Required
    return default


def typed_dict_fields(factory: Callable[..., object]) -> Fields:
    required: frozenset[str] = getattr(factory, "__required_keys__")
    hints = _annotations(factory)
    if not any(isinstance(hint, ForwardRef) for hint in hints.values()):
        return tuple((name, name in required) for name in hints)

    # Postponed annotations can hide Required and NotRequired from TypedDict.
    try:
        hints = get_type_hints(factory, include_extras=True)
    except NameError:
        # Keep the original annotations for types imported only by type checkers.
        pass
    return tuple(
        (name, _required(hint, name in required)) for name, hint in hints.items()
    )
