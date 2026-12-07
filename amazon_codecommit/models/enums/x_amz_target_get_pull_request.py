from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetPullRequest(str, Enum):
    CODE_COMMIT_20150413_GET_PULL_REQUEST = "CodeCommit_20150413.GetPullRequest"

    __str__ = str.__str__


XAmzTargetGetPullRequestOrStr: TypeAlias = Annotated[
    XAmzTargetGetPullRequest | str, open_enum_validator(XAmzTargetGetPullRequest)
]
