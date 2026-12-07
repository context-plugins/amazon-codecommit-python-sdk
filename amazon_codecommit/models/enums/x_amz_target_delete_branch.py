from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteBranch(str, Enum):
    CODE_COMMIT_20150413_DELETE_BRANCH = "CodeCommit_20150413.DeleteBranch"

    __str__ = str.__str__


XAmzTargetDeleteBranchOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteBranch | str, open_enum_validator(XAmzTargetDeleteBranch)
]
