from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPutCommentReaction(str, Enum):
    CODE_COMMIT_20150413_PUT_COMMENT_REACTION = "CodeCommit_20150413.PutCommentReaction"

    __str__ = str.__str__


XAmzTargetPutCommentReactionOrStr: TypeAlias = Annotated[
    XAmzTargetPutCommentReaction | str, open_enum_validator(XAmzTargetPutCommentReaction)
]
