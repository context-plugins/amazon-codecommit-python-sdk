from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FileModeFile(str, Enum):
    """The extrapolated file mode permissions for the file. Valid values include EXECUTABLE and NORMAL."""

    EXECUTABLE = "EXECUTABLE"
    NORMAL = "NORMAL"
    SYMLINK = "SYMLINK"

    __str__ = str.__str__


FileModeFileOrStr: TypeAlias = Annotated[FileModeFile | str, open_enum_validator(FileModeFile)]
