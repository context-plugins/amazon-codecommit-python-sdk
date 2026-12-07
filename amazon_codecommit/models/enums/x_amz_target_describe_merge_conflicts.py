from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeMergeConflicts(str, Enum):
    CODE_COMMIT_20150413_DESCRIBE_MERGE_CONFLICTS = "CodeCommit_20150413.DescribeMergeConflicts"

    __str__ = str.__str__


XAmzTargetDescribeMergeConflictsOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeMergeConflicts | str, open_enum_validator(XAmzTargetDescribeMergeConflicts)
]
