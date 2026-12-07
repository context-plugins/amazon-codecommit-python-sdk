from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Destination(str, Enum):
    """The file mode of a file in the destination of a merge or pull request."""

    EXECUTABLE = "EXECUTABLE"
    NORMAL = "NORMAL"
    SYMLINK = "SYMLINK"

    __str__ = str.__str__


DestinationOrStr: TypeAlias = Annotated[Destination | str, open_enum_validator(Destination)]
