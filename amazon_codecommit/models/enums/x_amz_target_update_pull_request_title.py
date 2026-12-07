from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdatePullRequestTitle(str, Enum):
    CODE_COMMIT_20150413_UPDATE_PULL_REQUEST_TITLE = "CodeCommit_20150413.UpdatePullRequestTitle"

    __str__ = str.__str__


XAmzTargetUpdatePullRequestTitleOrStr: TypeAlias = Annotated[
    XAmzTargetUpdatePullRequestTitle | str, open_enum_validator(XAmzTargetUpdatePullRequestTitle)
]
