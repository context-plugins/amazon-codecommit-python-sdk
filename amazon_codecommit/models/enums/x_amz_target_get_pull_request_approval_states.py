from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetPullRequestApprovalStates(str, Enum):
    CODE_COMMIT_20150413_GET_PULL_REQUEST_APPROVAL_STATES = "CodeCommit_20150413.GetPullRequestApprovalStates"

    __str__ = str.__str__


XAmzTargetGetPullRequestApprovalStatesOrStr: TypeAlias = Annotated[
    XAmzTargetGetPullRequestApprovalStates | str, open_enum_validator(XAmzTargetGetPullRequestApprovalStates)
]
