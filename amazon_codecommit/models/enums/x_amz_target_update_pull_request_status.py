from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdatePullRequestStatus(str, Enum):
    CODE_COMMIT_20150413_UPDATE_PULL_REQUEST_STATUS = "CodeCommit_20150413.UpdatePullRequestStatus"

    __str__ = str.__str__


XAmzTargetUpdatePullRequestStatusOrStr: TypeAlias = Annotated[
    XAmzTargetUpdatePullRequestStatus | str, open_enum_validator(XAmzTargetUpdatePullRequestStatus)
]
