from decimal import Decimal
from fractions import Fraction
from io import BytesIO
from pathlib import Path
from typing import get_args

from papilio_helpers.types import BytesLike, FileSource, JSONObject, Number, PathLike


def test_nested_json_values() -> None:
    data: JSONObject = {"rows": [None, 0, False, {"value": 1.5}], "label": ""}
    assert data["rows"] == [None, 0, False, {"value": 1.5}]


def test_file_sources_include_paths_buffers_and_open_files() -> None:
    path: PathLike = Path("example.bin")
    data: BytesLike = memoryview(b"example")
    with BytesIO(b"example") as stream:
        sources: list[FileSource] = [
            path,
            "example.bin",
            data,
            b"",
            bytearray(),
            stream,
        ]
        assert sources[-1] is stream
        assert not stream.closed


def test_number_includes_decimal_and_fraction() -> None:
    assert get_args(Number) == (int, float, Decimal, Fraction)
