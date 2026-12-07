from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeletePullRequestApprovalRule(str, Enum):
    CODE_COMMIT_20150413_DELETE_PULL_REQUEST_APPROVAL_RULE = "CodeCommit_20150413.DeletePullRequestApprovalRule"

    __str__ = str.__str__


XAmzTargetDeletePullRequestApprovalRuleOrStr: TypeAlias = Annotated[
    XAmzTargetDeletePullRequestApprovalRule | str, open_enum_validator(XAmzTargetDeletePullRequestApprovalRule)
]
