from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PullRequestStatusListPullRequestsInput(str, Enum):
    """Optional. The status of the pull request. If used, this refines the results to the pull requests that match the
    specified status."""

    OPEN = "OPEN"
    CLOSED = "CLOSED"

    __str__ = str.__str__


PullRequestStatusListPullRequestsInputOrStr: TypeAlias = Annotated[
    PullRequestStatusListPullRequestsInput | str, open_enum_validator(PullRequestStatusListPullRequestsInput)
]
