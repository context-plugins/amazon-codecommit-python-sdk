from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsCodeCommitBranchApi(str, Enum):
    CODE_COMMIT_20150413_CREATE_BRANCH = "CodeCommit_20150413.CreateBranch"

    __str__ = str.__str__


XAmzTargetAwsCodeCommitBranchApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsCodeCommitBranchApi | str, open_enum_validator(XAmzTargetAwsCodeCommitBranchApi)
]
