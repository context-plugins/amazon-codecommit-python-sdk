from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPostCommentReply(str, Enum):
    CODE_COMMIT_20150413_POST_COMMENT_REPLY = "CodeCommit_20150413.PostCommentReply"

    __str__ = str.__str__


XAmzTargetPostCommentReplyOrStr: TypeAlias = Annotated[
    XAmzTargetPostCommentReply | str, open_enum_validator(XAmzTargetPostCommentReply)
]
