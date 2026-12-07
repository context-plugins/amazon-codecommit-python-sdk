from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteCommentContent(str, Enum):
    CODE_COMMIT_20150413_DELETE_COMMENT_CONTENT = "CodeCommit_20150413.DeleteCommentContent"

    __str__ = str.__str__


XAmzTargetDeleteCommentContentOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteCommentContent | str, open_enum_validator(XAmzTargetDeleteCommentContent)
]
