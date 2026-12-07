from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetBlob(str, Enum):
    CODE_COMMIT_20150413_GET_BLOB = "CodeCommit_20150413.GetBlob"

    __str__ = str.__str__


XAmzTargetGetBlobOrStr: TypeAlias = Annotated[XAmzTargetGetBlob | str, open_enum_validator(XAmzTargetGetBlob)]
