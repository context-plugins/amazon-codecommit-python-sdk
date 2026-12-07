from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateCommit(str, Enum):
    CODE_COMMIT_20150413_CREATE_COMMIT = "CodeCommit_20150413.CreateCommit"

    __str__ = str.__str__


XAmzTargetCreateCommitOrStr: TypeAlias = Annotated[
    XAmzTargetCreateCommit | str, open_enum_validator(XAmzTargetCreateCommit)
]
