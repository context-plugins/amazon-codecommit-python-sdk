from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FileModeAwsCodeCommitOperationsApi(str, Enum):
    """The file mode to apply during conflict resoltion."""

    EXECUTABLE = "EXECUTABLE"
    NORMAL = "NORMAL"
    SYMLINK = "SYMLINK"

    __str__ = str.__str__


FileModeAwsCodeCommitOperationsApiOrStr: TypeAlias = Annotated[
    FileModeAwsCodeCommitOperationsApi | str, open_enum_validator(FileModeAwsCodeCommitOperationsApi)
]
