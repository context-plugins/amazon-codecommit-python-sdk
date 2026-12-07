from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PullRequestStatusPullRequest(str, Enum):
    """The status of the pull request. Pull request status can only change from OPEN to CLOSED."""

    OPEN = "OPEN"
    CLOSED = "CLOSED"

    __str__ = str.__str__


PullRequestStatusPullRequestOrStr: TypeAlias = Annotated[
    PullRequestStatusPullRequest | str, open_enum_validator(PullRequestStatusPullRequest)
]
