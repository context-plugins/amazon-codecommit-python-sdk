from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetFolder(str, Enum):
    CODE_COMMIT_20150413_GET_FOLDER = "CodeCommit_20150413.GetFolder"

    __str__ = str.__str__


XAmzTargetGetFolderOrStr: TypeAlias = Annotated[XAmzTargetGetFolder | str, open_enum_validator(XAmzTargetGetFolder)]
