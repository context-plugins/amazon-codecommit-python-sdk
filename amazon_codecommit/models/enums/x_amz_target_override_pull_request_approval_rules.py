from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetOverridePullRequestApprovalRules(str, Enum):
    CODE_COMMIT_20150413_OVERRIDE_PULL_REQUEST_APPROVAL_RULES = "CodeCommit_20150413.OverridePullRequestApprovalRules"

    __str__ = str.__str__


XAmzTargetOverridePullRequestApprovalRulesOrStr: TypeAlias = Annotated[
    XAmzTargetOverridePullRequestApprovalRules | str, open_enum_validator(XAmzTargetOverridePullRequestApprovalRules)
]
