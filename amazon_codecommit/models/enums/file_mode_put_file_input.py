from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FileModePutFileInput(str, Enum):
    """The file mode permissions of the blob. Valid file mode permissions are listed here."""

    EXECUTABLE = "EXECUTABLE"
    NORMAL = "NORMAL"
    SYMLINK = "SYMLINK"

    __str__ = str.__str__


FileModePutFileInputOrStr: TypeAlias = Annotated[FileModePutFileInput | str, open_enum_validator(FileModePutFileInput)]
