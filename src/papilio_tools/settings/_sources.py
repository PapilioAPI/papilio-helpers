from pathlib import Path

from pydantic_settings import (
    BaseSettings,
    InitSettingsSource,
    JsonConfigSettingsSource,
    PydanticBaseSettingsSource,
    TomlConfigSettingsSource,
    YamlConfigSettingsSource,
)

from ._ini import read_ini

_SOURCES = {
    ".json": JsonConfigSettingsSource,
    ".toml": TomlConfigSettingsSource,
    ".yaml": YamlConfigSettingsSource,
    ".yml": YamlConfigSettingsSource,
}


def file_source(
    settings_cls: type[BaseSettings], path: Path
) -> PydanticBaseSettingsSource:
    suffix = path.suffix.lower()
    if suffix == ".ini":
        values = read_ini(path)
        return InitSettingsSource(settings_cls, values)

    source = _SOURCES.get(suffix)
    if source is None:
        raise ValueError(f"Unsupported settings file format: {path}")
    return source(settings_cls, path)
