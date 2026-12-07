from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsCodeCommitOperationsApi(str, Enum):
    CODE_COMMIT_20150413_EVALUATE_PULL_REQUEST_APPROVAL_RULES = "CodeCommit_20150413.EvaluatePullRequestApprovalRules"

    __str__ = str.__str__


XAmzTargetAwsCodeCommitOperationsApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsCodeCommitOperationsApi | str, open_enum_validator(XAmzTargetAwsCodeCommitOperationsApi)
]
