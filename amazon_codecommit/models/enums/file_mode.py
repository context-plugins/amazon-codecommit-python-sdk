from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FileMode(str, Enum):
    """The extrapolated file mode permissions for the file. Valid values include EXECUTABLE and NORMAL."""

    EXECUTABLE = "EXECUTABLE"
    NORMAL = "NORMAL"
    SYMLINK = "SYMLINK"

    __str__ = str.__str__


FileModeOrStr: TypeAlias = Annotated[FileMode | str, open_enum_validator(FileMode)]
