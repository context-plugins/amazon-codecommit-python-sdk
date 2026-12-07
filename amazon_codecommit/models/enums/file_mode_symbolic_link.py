from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FileModeSymbolicLink(str, Enum):
    """The file mode permissions of the blob that cotains information about the symbolic link."""

    EXECUTABLE = "EXECUTABLE"
    NORMAL = "NORMAL"
    SYMLINK = "SYMLINK"

    __str__ = str.__str__


FileModeSymbolicLinkOrStr: TypeAlias = Annotated[FileModeSymbolicLink | str, open_enum_validator(FileModeSymbolicLink)]
