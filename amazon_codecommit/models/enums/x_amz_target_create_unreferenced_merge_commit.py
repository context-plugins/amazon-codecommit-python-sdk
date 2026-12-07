from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateUnreferencedMergeCommit(str, Enum):
    CODE_COMMIT_20150413_CREATE_UNREFERENCED_MERGE_COMMIT = "CodeCommit_20150413.CreateUnreferencedMergeCommit"

    __str__ = str.__str__


XAmzTargetCreateUnreferencedMergeCommitOrStr: TypeAlias = Annotated[
    XAmzTargetCreateUnreferencedMergeCommit | str, open_enum_validator(XAmzTargetCreateUnreferencedMergeCommit)
]
