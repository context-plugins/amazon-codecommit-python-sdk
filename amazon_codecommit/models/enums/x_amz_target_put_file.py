from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPutFile(str, Enum):
    CODE_COMMIT_20150413_PUT_FILE = "CodeCommit_20150413.PutFile"

    __str__ = str.__str__


XAmzTargetPutFileOrStr: TypeAlias = Annotated[XAmzTargetPutFile | str, open_enum_validator(XAmzTargetPutFile)]
