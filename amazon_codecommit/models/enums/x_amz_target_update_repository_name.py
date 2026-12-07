from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateRepositoryName(str, Enum):
    CODE_COMMIT_20150413_UPDATE_REPOSITORY_NAME = "CodeCommit_20150413.UpdateRepositoryName"

    __str__ = str.__str__


XAmzTargetUpdateRepositoryNameOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateRepositoryName | str, open_enum_validator(XAmzTargetUpdateRepositoryName)
]
