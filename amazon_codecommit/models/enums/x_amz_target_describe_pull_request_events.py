from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribePullRequestEvents(str, Enum):
    CODE_COMMIT_20150413_DESCRIBE_PULL_REQUEST_EVENTS = "CodeCommit_20150413.DescribePullRequestEvents"

    __str__ = str.__str__


XAmzTargetDescribePullRequestEventsOrStr: TypeAlias = Annotated[
    XAmzTargetDescribePullRequestEvents | str, open_enum_validator(XAmzTargetDescribePullRequestEvents)
]
