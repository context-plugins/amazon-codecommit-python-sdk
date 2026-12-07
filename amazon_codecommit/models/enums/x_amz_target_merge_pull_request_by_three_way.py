from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetMergePullRequestByThreeWay(str, Enum):
    CODE_COMMIT_20150413_MERGE_PULL_REQUEST_BY_THREE_WAY = "CodeCommit_20150413.MergePullRequestByThreeWay"

    __str__ = str.__str__


XAmzTargetMergePullRequestByThreeWayOrStr: TypeAlias = Annotated[
    XAmzTargetMergePullRequestByThreeWay | str, open_enum_validator(XAmzTargetMergePullRequestByThreeWay)
]
