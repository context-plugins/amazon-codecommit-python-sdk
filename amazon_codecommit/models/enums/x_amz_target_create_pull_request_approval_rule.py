from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreatePullRequestApprovalRule(str, Enum):
    CODE_COMMIT_20150413_CREATE_PULL_REQUEST_APPROVAL_RULE = "CodeCommit_20150413.CreatePullRequestApprovalRule"

    __str__ = str.__str__


XAmzTargetCreatePullRequestApprovalRuleOrStr: TypeAlias = Annotated[
    XAmzTargetCreatePullRequestApprovalRule | str, open_enum_validator(XAmzTargetCreatePullRequestApprovalRule)
]
