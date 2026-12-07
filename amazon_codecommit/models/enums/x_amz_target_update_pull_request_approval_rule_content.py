from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdatePullRequestApprovalRuleContent(str, Enum):
    CODE_COMMIT_20150413_UPDATE_PULL_REQUEST_APPROVAL_RULE_CONTENT = "CodeCommit_20150413.UpdatePullRequestApprovalRuleContent"

    __str__ = str.__str__


XAmzTargetUpdatePullRequestApprovalRuleContentOrStr: TypeAlias = Annotated[
    XAmzTargetUpdatePullRequestApprovalRuleContent | str,
    open_enum_validator(XAmzTargetUpdatePullRequestApprovalRuleContent),
]
