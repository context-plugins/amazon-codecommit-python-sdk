from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetCommentsForPullRequest(str, Enum):
    CODE_COMMIT_20150413_GET_COMMENTS_FOR_PULL_REQUEST = "CodeCommit_20150413.GetCommentsForPullRequest"

    __str__ = str.__str__


XAmzTargetGetCommentsForPullRequestOrStr: TypeAlias = Annotated[
    XAmzTargetGetCommentsForPullRequest | str, open_enum_validator(XAmzTargetGetCommentsForPullRequest)
]
