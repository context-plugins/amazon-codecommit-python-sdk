from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetMergeBranchesByThreeWay(str, Enum):
    CODE_COMMIT_20150413_MERGE_BRANCHES_BY_THREE_WAY = "CodeCommit_20150413.MergeBranchesByThreeWay"

    __str__ = str.__str__


XAmzTargetMergeBranchesByThreeWayOrStr: TypeAlias = Annotated[
    XAmzTargetMergeBranchesByThreeWay | str, open_enum_validator(XAmzTargetMergeBranchesByThreeWay)
]
