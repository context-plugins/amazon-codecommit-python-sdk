from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdatePullRequestApprovalState(str, Enum):
    CODE_COMMIT_20150413_UPDATE_PULL_REQUEST_APPROVAL_STATE = "CodeCommit_20150413.UpdatePullRequestApprovalState"

    __str__ = str.__str__


XAmzTargetUpdatePullRequestApprovalStateOrStr: TypeAlias = Annotated[
    XAmzTargetUpdatePullRequestApprovalState | str, open_enum_validator(XAmzTargetUpdatePullRequestApprovalState)
]
