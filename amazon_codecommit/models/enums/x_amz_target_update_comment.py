from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateComment(str, Enum):
    CODE_COMMIT_20150413_UPDATE_COMMENT = "CodeCommit_20150413.UpdateComment"

    __str__ = str.__str__


XAmzTargetUpdateCommentOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateComment | str, open_enum_validator(XAmzTargetUpdateComment)
]
