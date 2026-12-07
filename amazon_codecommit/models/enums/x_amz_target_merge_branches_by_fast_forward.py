from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetMergeBranchesByFastForward(str, Enum):
    CODE_COMMIT_20150413_MERGE_BRANCHES_BY_FAST_FORWARD = "CodeCommit_20150413.MergeBranchesByFastForward"

    __str__ = str.__str__


XAmzTargetMergeBranchesByFastForwardOrStr: TypeAlias = Annotated[
    XAmzTargetMergeBranchesByFastForward | str, open_enum_validator(XAmzTargetMergeBranchesByFastForward)
]
