from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdatePullRequestDescription(str, Enum):
    CODE_COMMIT_20150413_UPDATE_PULL_REQUEST_DESCRIPTION = "CodeCommit_20150413.UpdatePullRequestDescription"

    __str__ = str.__str__


XAmzTargetUpdatePullRequestDescriptionOrStr: TypeAlias = Annotated[
    XAmzTargetUpdatePullRequestDescription | str, open_enum_validator(XAmzTargetUpdatePullRequestDescription)
]
