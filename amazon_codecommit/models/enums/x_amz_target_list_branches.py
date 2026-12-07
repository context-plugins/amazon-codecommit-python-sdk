from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListBranches(str, Enum):
    CODE_COMMIT_20150413_LIST_BRANCHES = "CodeCommit_20150413.ListBranches"

    __str__ = str.__str__


XAmzTargetListBranchesOrStr: TypeAlias = Annotated[
    XAmzTargetListBranches | str, open_enum_validator(XAmzTargetListBranches)
]
