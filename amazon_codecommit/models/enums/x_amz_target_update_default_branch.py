from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateDefaultBranch(str, Enum):
    CODE_COMMIT_20150413_UPDATE_DEFAULT_BRANCH = "CodeCommit_20150413.UpdateDefaultBranch"

    __str__ = str.__str__


XAmzTargetUpdateDefaultBranchOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateDefaultBranch | str, open_enum_validator(XAmzTargetUpdateDefaultBranch)
]
