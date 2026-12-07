from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetCommit(str, Enum):
    CODE_COMMIT_20150413_GET_COMMIT = "CodeCommit_20150413.GetCommit"

    __str__ = str.__str__


XAmzTargetGetCommitOrStr: TypeAlias = Annotated[XAmzTargetGetCommit | str, open_enum_validator(XAmzTargetGetCommit)]
