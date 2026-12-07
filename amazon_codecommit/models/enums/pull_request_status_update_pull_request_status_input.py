from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PullRequestStatusUpdatePullRequestStatusInput(str, Enum):
    """The status of the pull request. The only valid operations are to update the status from OPEN to OPEN, OPEN to
    CLOSED or from CLOSED to CLOSED."""

    OPEN = "OPEN"
    CLOSED = "CLOSED"

    __str__ = str.__str__


PullRequestStatusUpdatePullRequestStatusInputOrStr: TypeAlias = Annotated[
    PullRequestStatusUpdatePullRequestStatusInput | str,
    open_enum_validator(PullRequestStatusUpdatePullRequestStatusInput),
]
