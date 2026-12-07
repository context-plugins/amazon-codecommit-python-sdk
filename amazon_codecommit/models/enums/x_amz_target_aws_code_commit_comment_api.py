from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsCodeCommitCommentApi(str, Enum):
    CODE_COMMIT_20150413_GET_COMMENT = "CodeCommit_20150413.GetComment"

    __str__ = str.__str__


XAmzTargetAwsCodeCommitCommentApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsCodeCommitCommentApi | str, open_enum_validator(XAmzTargetAwsCodeCommitCommentApi)
]
