from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FileModeAwsCodeCommitFileApi(str, Enum):
    """The extrapolated file mode permissions of the blob. Valid values include strings such as EXECUTABLE and not
    numeric values. The file mode permissions returned by this API are not the standard file mode permission values,
    such as 100644, but rather extrapolated values. See the supported return values."""

    EXECUTABLE = "EXECUTABLE"
    NORMAL = "NORMAL"
    SYMLINK = "SYMLINK"

    __str__ = str.__str__


FileModeAwsCodeCommitFileApiOrStr: TypeAlias = Annotated[
    FileModeAwsCodeCommitFileApi | str, open_enum_validator(FileModeAwsCodeCommitFileApi)
]
