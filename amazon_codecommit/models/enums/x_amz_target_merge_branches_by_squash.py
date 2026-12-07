from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetMergeBranchesBySquash(str, Enum):
    CODE_COMMIT_20150413_MERGE_BRANCHES_BY_SQUASH = "CodeCommit_20150413.MergeBranchesBySquash"

    __str__ = str.__str__


XAmzTargetMergeBranchesBySquashOrStr: TypeAlias = Annotated[
    XAmzTargetMergeBranchesBySquash | str, open_enum_validator(XAmzTargetMergeBranchesBySquash)
]
