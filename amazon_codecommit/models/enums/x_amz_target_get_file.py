from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetFile(str, Enum):
    CODE_COMMIT_20150413_GET_FILE = "CodeCommit_20150413.GetFile"

    __str__ = str.__str__


XAmzTargetGetFileOrStr: TypeAlias = Annotated[XAmzTargetGetFile | str, open_enum_validator(XAmzTargetGetFile)]
