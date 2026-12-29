from typing import TypeVar

from msgspec import Struct, convert
from msgspec.structs import fields

from ._fields import Target

Record = TypeVar("Record", bound=Struct)


def struct_target(record: type[Record]) -> Target[Record]:
    members = fields(record)
    names = tuple((member.name, member.required) for member in members)
    aliases = {
        member.name: member.encode_name
        for member in members
        if member.name != member.encode_name
    }

    def build(values: dict[str, object]) -> Record:
        if aliases:
            values = {aliases.get(name, name): value for name, value in values.items()}
        return convert(values, type=record)

    return Target(names, build)
