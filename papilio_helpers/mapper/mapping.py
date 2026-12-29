from collections.abc import Callable
from typing import TypeVar, overload

from ._fields import source_fields
from ._source import positional, read
from ._target import target_for

S = TypeVar("S")
T = TypeVar("T")


@overload
def to(factory: Callable[..., T], /) -> Callable[[object], T]: ...


@overload
def to(
    factory: Callable[..., T], /, **fields: Callable[[S], object]
) -> Callable[[S], T]: ...


def to(
    factory: Callable[..., T], /, **fields: Callable[[S], object]
) -> Callable[[S], T]:
    """Prepare a converter once. Selectors take precedence over named reads."""
    target = target_for(factory)
    selected = fields.keys()
    required, optional = source_fields(target, selected)
    if target.positional and not fields and not optional and len(required) > 1:
        return positional(factory, required)

    build = target.build
    selectors = fields.items()
    if not required and not optional:

        def explicit(source: S) -> T:
            values = {name: select(source) for name, select in selectors}
            return build(values)

        return explicit

    def convert(source: S) -> T:
        values = read(source, required, optional)
        for name, select in selectors:
            values[name] = select(source)
        return build(values)

    return convert
