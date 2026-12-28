"""Shared annotations without runtime validation or application defaults."""

from decimal import Decimal
from fractions import Fraction
from os import PathLike as OSPathLike
from typing import BinaryIO, Literal, TypeAlias

__all__ = [
    "BytesLike",
    "FileSource",
    "JSONObject",
    "JSONValue",
    "Number",
    "PathLike",
    "SortDirection",
]

JSONValue: TypeAlias = (
    None | bool | int | float | str | list["JSONValue"] | dict[str, "JSONValue"]
)
JSONObject: TypeAlias = dict[str, JSONValue]

PathLike: TypeAlias = str | OSPathLike[str]
BytesLike: TypeAlias = bytes | bytearray | memoryview
# Bytes represent content. Only text paths and path objects name files.
FileSource: TypeAlias = PathLike | BytesLike | BinaryIO

Number: TypeAlias = int | float | Decimal | Fraction
SortDirection: TypeAlias = Literal["asc", "desc"]
