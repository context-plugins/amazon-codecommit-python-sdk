from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class BaseObjectTypes(str, Enum):
    """The type of the object in the base commit of the merge."""

    FILE = "FILE"
    DIRECTORY = "DIRECTORY"
    GIT_LINK = "GIT_LINK"
    SYMBOLIC_LINK = "SYMBOLIC_LINK"

    __str__ = str.__str__


BaseObjectTypesOrStr: TypeAlias = Annotated[BaseObjectTypes | str, open_enum_validator(BaseObjectTypes)]
