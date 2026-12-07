from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetMergePullRequestByFastForward(str, Enum):
    CODE_COMMIT_20150413_MERGE_PULL_REQUEST_BY_FAST_FORWARD = "CodeCommit_20150413.MergePullRequestByFastForward"

    __str__ = str.__str__


XAmzTargetMergePullRequestByFastForwardOrStr: TypeAlias = Annotated[
    XAmzTargetMergePullRequestByFastForward | str, open_enum_validator(XAmzTargetMergePullRequestByFastForward)
]
