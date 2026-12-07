from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetPullRequestOverrideState(str, Enum):
    CODE_COMMIT_20150413_GET_PULL_REQUEST_OVERRIDE_STATE = "CodeCommit_20150413.GetPullRequestOverrideState"

    __str__ = str.__str__


XAmzTargetGetPullRequestOverrideStateOrStr: TypeAlias = Annotated[
    XAmzTargetGetPullRequestOverrideState | str, open_enum_validator(XAmzTargetGetPullRequestOverrideState)
]
