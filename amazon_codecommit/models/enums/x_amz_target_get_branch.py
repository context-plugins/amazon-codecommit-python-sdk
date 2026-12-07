from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetBranch(str, Enum):
    CODE_COMMIT_20150413_GET_BRANCH = "CodeCommit_20150413.GetBranch"

    __str__ = str.__str__


XAmzTargetGetBranchOrStr: TypeAlias = Annotated[XAmzTargetGetBranch | str, open_enum_validator(XAmzTargetGetBranch)]
