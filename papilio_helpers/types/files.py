from os import PathLike as OSPathLike
from typing import BinaryIO, TypeAlias

PathLike: TypeAlias = str | OSPathLike[str]
BytesLike: TypeAlias = bytes | bytearray | memoryview
# Bytes represent content. Only text paths and path objects name files.
FileSource: TypeAlias = PathLike | BytesLike | BinaryIO
