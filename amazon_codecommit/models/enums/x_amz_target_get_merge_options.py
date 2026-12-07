from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetMergeOptions(str, Enum):
    CODE_COMMIT_20150413_GET_MERGE_OPTIONS = "CodeCommit_20150413.GetMergeOptions"

    __str__ = str.__str__


XAmzTargetGetMergeOptionsOrStr: TypeAlias = Annotated[
    XAmzTargetGetMergeOptions | str, open_enum_validator(XAmzTargetGetMergeOptions)
]
