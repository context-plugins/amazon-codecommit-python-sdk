from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ApprovalStatus(str, Enum):
    """The approval status for the pull request."""

    APPROVE = "APPROVE"
    REVOKE = "REVOKE"

    __str__ = str.__str__


ApprovalStatusOrStr: TypeAlias = Annotated[ApprovalStatus | str, open_enum_validator(ApprovalStatus)]
