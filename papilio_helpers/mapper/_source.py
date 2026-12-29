from collections.abc import Callable, Mapping
from operator import attrgetter, itemgetter
from typing import TypeGuard, TypeVar, cast

T = TypeVar("T")
_MISSING = object()


def _is_mapping(source: object) -> TypeGuard[Mapping[str, object]]:
    return type(source) is dict or isinstance(source, Mapping)


def _mapping_values(
    source: Mapping[str, object], required: tuple[str, ...], optional: tuple[str, ...]
) -> dict[str, object]:
    values: dict[str, object] = {}
    for name in required:
        value = source.get(name, _MISSING)
        if value is _MISSING:
            raise KeyError(name)
        values[name] = value
    for name in optional:
        value = source.get(name, _MISSING)
        if value is not _MISSING:
            values[name] = value
    return values


def _attribute_values(
    source: object, required: tuple[str, ...], optional: tuple[str, ...]
) -> dict[str, object]:
    values: dict[str, object] = {name: getattr(source, name) for name in required}
    for name in optional:
        try:
            values[name] = getattr(source, name)
        except AttributeError:
            # A declared descriptor that failed is not an absent optional field.
            for kind in type(source).__mro__:
                if name in kind.__dict__:
                    raise
    return values


def positional(
    factory: Callable[..., T], names: tuple[str, ...]
) -> Callable[[object], T]:
    attrs: Callable[[object], tuple[object, ...]] = attrgetter(*names)
    key_reader = cast(Callable[..., Callable[[object], tuple[object, ...]]], itemgetter)
    keys = key_reader(*names)

    def convert(source: object) -> T:
        kind = type(source)
        if kind is dict:
            values = keys(source)
            return factory(*values)
        if _is_mapping(source):
            fields = _mapping_values(source, names, ())
            return factory(**fields)
        values = attrs(source)
        return factory(*values)

    return convert


def read(
    source: object, required: tuple[str, ...], optional: tuple[str, ...]
) -> dict[str, object]:
    if _is_mapping(source):
        return _mapping_values(source, required, optional)
    return _attribute_values(source, required, optional)
