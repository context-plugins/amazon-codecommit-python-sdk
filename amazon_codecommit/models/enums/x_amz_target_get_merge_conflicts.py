from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetMergeConflicts(str, Enum):
    CODE_COMMIT_20150413_GET_MERGE_CONFLICTS = "CodeCommit_20150413.GetMergeConflicts"

    __str__ = str.__str__


XAmzTargetGetMergeConflictsOrStr: TypeAlias = Annotated[
    XAmzTargetGetMergeConflicts | str, open_enum_validator(XAmzTargetGetMergeConflicts)
]
