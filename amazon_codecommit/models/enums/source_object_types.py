from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SourceObjectTypes(str, Enum):
    """The type of the object in the source branch."""

    FILE = "FILE"
    DIRECTORY = "DIRECTORY"
    GIT_LINK = "GIT_LINK"
    SYMBOLIC_LINK = "SYMBOLIC_LINK"

    __str__ = str.__str__


SourceObjectTypesOrStr: TypeAlias = Annotated[SourceObjectTypes | str, open_enum_validator(SourceObjectTypes)]
