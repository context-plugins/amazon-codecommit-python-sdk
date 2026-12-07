from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsCodeCommitPullRequestApi(str, Enum):
    CODE_COMMIT_20150413_CREATE_PULL_REQUEST = "CodeCommit_20150413.CreatePullRequest"

    __str__ = str.__str__


XAmzTargetAwsCodeCommitPullRequestApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsCodeCommitPullRequestApi | str, open_enum_validator(XAmzTargetAwsCodeCommitPullRequestApi)
]
