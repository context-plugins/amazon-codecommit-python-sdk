from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetMergeCommit(str, Enum):
    CODE_COMMIT_20150413_GET_MERGE_COMMIT = "CodeCommit_20150413.GetMergeCommit"

    __str__ = str.__str__


XAmzTargetGetMergeCommitOrStr: TypeAlias = Annotated[
    XAmzTargetGetMergeCommit | str, open_enum_validator(XAmzTargetGetMergeCommit)
]
