from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DestinationObjectTypes(str, Enum):
    """The type of the object in the destination branch."""

    FILE = "FILE"
    DIRECTORY = "DIRECTORY"
    GIT_LINK = "GIT_LINK"
    SYMBOLIC_LINK = "SYMBOLIC_LINK"

    __str__ = str.__str__


DestinationObjectTypesOrStr: TypeAlias = Annotated[
    DestinationObjectTypes | str, open_enum_validator(DestinationObjectTypes)
]
