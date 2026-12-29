from collections.abc import Callable, KeysView
from dataclasses import dataclass
from inspect import Parameter, signature
from typing import Generic, TypeVar

T = TypeVar("T", covariant=True)
Fields = tuple[tuple[str, bool], ...]
_NEEDS_FACTORY = (
    "Mapper destinations need named parameters; wrap the callable in a factory"
)


@dataclass(frozen=True, slots=True)
class Target(Generic[T]):
    fields: Fields
    build: Callable[[dict[str, object]], T]
    accepts_extra: bool = False
    positional: bool = False


def constructor_target(factory: Callable[..., T]) -> Target[T]:
    def build(values: dict[str, object]) -> T:
        return factory(**values)

    try:
        parameters = signature(factory).parameters.values()
    except (TypeError, ValueError) as error:
        raise TypeError(_NEEDS_FACTORY) from error

    named: list[tuple[str, bool]] = []
    accepts_extra = False
    positional = True
    for parameter in parameters:
        if parameter.kind is Parameter.POSITIONAL_ONLY:
            raise TypeError(_NEEDS_FACTORY)
        if parameter.kind is Parameter.VAR_KEYWORD:
            accepts_extra = True
        elif parameter.kind is not Parameter.VAR_POSITIONAL:
            required = parameter.default is Parameter.empty
            named.append((parameter.name, required))
            positional &= parameter.kind is Parameter.POSITIONAL_OR_KEYWORD
    fields = tuple(named)
    return Target(fields, build, accepts_extra, positional)


def source_fields(
    target: Target[T], selected: KeysView[str]
) -> tuple[tuple[str, ...], tuple[str, ...]]:
    """Exclude explicit selectors before preparing any source access."""
    if not target.accepts_extra:
        unknown = selected - {name for name, _ in target.fields}
        if unknown:
            ordered = sorted(unknown)
            names = ", ".join(ordered)
            raise TypeError(f"Unknown destination fields: {names}")
    elif not target.fields and not selected:
        raise TypeError("A destination without named fields needs explicit selectors")

    required: list[str] = []
    optional: list[str] = []
    for name, needed in target.fields:
        if name not in selected:
            group = required if needed else optional
            group.append(name)
    return tuple(required), tuple(optional)
