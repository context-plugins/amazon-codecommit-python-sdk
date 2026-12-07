from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPostCommentForPullRequest(str, Enum):
    CODE_COMMIT_20150413_POST_COMMENT_FOR_PULL_REQUEST = "CodeCommit_20150413.PostCommentForPullRequest"

    __str__ = str.__str__


XAmzTargetPostCommentForPullRequestOrStr: TypeAlias = Annotated[
    XAmzTargetPostCommentForPullRequest | str, open_enum_validator(XAmzTargetPostCommentForPullRequest)
]
