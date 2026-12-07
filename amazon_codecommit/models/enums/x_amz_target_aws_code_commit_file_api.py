from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsCodeCommitFileApi(str, Enum):
    CODE_COMMIT_20150413_DELETE_FILE = "CodeCommit_20150413.DeleteFile"

    __str__ = str.__str__


XAmzTargetAwsCodeCommitFileApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsCodeCommitFileApi | str, open_enum_validator(XAmzTargetAwsCodeCommitFileApi)
]
