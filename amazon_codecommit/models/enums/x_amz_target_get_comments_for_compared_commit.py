from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetCommentsForComparedCommit(str, Enum):
    CODE_COMMIT_20150413_GET_COMMENTS_FOR_COMPARED_COMMIT = "CodeCommit_20150413.GetCommentsForComparedCommit"

    __str__ = str.__str__


XAmzTargetGetCommentsForComparedCommitOrStr: TypeAlias = Annotated[
    XAmzTargetGetCommentsForComparedCommit | str, open_enum_validator(XAmzTargetGetCommentsForComparedCommit)
]
