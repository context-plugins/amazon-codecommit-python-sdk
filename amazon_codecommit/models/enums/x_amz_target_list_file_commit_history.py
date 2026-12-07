from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListFileCommitHistory(str, Enum):
    CODE_COMMIT_20150413_LIST_FILE_COMMIT_HISTORY = "CodeCommit_20150413.ListFileCommitHistory"

    __str__ = str.__str__


XAmzTargetListFileCommitHistoryOrStr: TypeAlias = Annotated[
    XAmzTargetListFileCommitHistory | str, open_enum_validator(XAmzTargetListFileCommitHistory)
]
