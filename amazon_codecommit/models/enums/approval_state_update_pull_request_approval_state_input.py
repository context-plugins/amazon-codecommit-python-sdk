from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ApprovalStateUpdatePullRequestApprovalStateInput(str, Enum):
    """The approval state to associate with the user on the pull request."""

    APPROVE = "APPROVE"
    REVOKE = "REVOKE"

    __str__ = str.__str__


ApprovalStateUpdatePullRequestApprovalStateInputOrStr: TypeAlias = Annotated[
    ApprovalStateUpdatePullRequestApprovalStateInput | str,
    open_enum_validator(ApprovalStateUpdatePullRequestApprovalStateInput),
]
