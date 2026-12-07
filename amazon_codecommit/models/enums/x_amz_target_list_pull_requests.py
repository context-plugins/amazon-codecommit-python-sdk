from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListPullRequests(str, Enum):
    CODE_COMMIT_20150413_LIST_PULL_REQUESTS = "CodeCommit_20150413.ListPullRequests"

    __str__ = str.__str__


XAmzTargetListPullRequestsOrStr: TypeAlias = Annotated[
    XAmzTargetListPullRequests | str, open_enum_validator(XAmzTargetListPullRequests)
]
