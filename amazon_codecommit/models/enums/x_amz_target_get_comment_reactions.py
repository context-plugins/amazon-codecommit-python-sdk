from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetCommentReactions(str, Enum):
    CODE_COMMIT_20150413_GET_COMMENT_REACTIONS = "CodeCommit_20150413.GetCommentReactions"

    __str__ = str.__str__


XAmzTargetGetCommentReactionsOrStr: TypeAlias = Annotated[
    XAmzTargetGetCommentReactions | str, open_enum_validator(XAmzTargetGetCommentReactions)
]
