from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPostCommentForComparedCommit(str, Enum):
    CODE_COMMIT_20150413_POST_COMMENT_FOR_COMPARED_COMMIT = "CodeCommit_20150413.PostCommentForComparedCommit"

    __str__ = str.__str__


XAmzTargetPostCommentForComparedCommitOrStr: TypeAlias = Annotated[
    XAmzTargetPostCommentForComparedCommit | str, open_enum_validator(XAmzTargetPostCommentForComparedCommit)
]
