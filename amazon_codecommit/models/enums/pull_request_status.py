from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PullRequestStatus(str, Enum):
    """The changed status of the pull request."""

    OPEN = "OPEN"
    CLOSED = "CLOSED"

    __str__ = str.__str__


PullRequestStatusOrStr: TypeAlias = Annotated[PullRequestStatus | str, open_enum_validator(PullRequestStatus)]
