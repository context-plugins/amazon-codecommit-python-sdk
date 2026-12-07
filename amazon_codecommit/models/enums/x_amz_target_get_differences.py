from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetDifferences(str, Enum):
    CODE_COMMIT_20150413_GET_DIFFERENCES = "CodeCommit_20150413.GetDifferences"

    __str__ = str.__str__


XAmzTargetGetDifferencesOrStr: TypeAlias = Annotated[
    XAmzTargetGetDifferences | str, open_enum_validator(XAmzTargetGetDifferences)
]
