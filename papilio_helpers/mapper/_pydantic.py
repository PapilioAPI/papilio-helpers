from typing import TypeVar

from pydantic import BaseModel

from ._fields import Target

Model = TypeVar("Model", bound=BaseModel)


def model_target(model: type[Model]) -> Target[Model]:
    fields = tuple(
        (name, info.is_required()) for name, info in model.model_fields.items()
    )
    validate = model.model_validate
    if model.__pydantic_root_model__:

        def root(values: dict[str, object]) -> Model:
            return validate(values["root"]) if "root" in values else model()

        return Target(fields, root)

    def build(values: dict[str, object]) -> Model:
        return validate(values, by_name=True, by_alias=False)

    return Target(fields, build)
