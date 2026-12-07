from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateRepositoryDescription(str, Enum):
    CODE_COMMIT_20150413_UPDATE_REPOSITORY_DESCRIPTION = "CodeCommit_20150413.UpdateRepositoryDescription"

    __str__ = str.__str__


XAmzTargetUpdateRepositoryDescriptionOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateRepositoryDescription | str, open_enum_validator(XAmzTargetUpdateRepositoryDescription)
]
