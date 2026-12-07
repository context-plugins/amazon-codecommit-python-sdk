from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ApprovalState(str, Enum):
    """The state of the approval, APPROVE or REVOKE. REVOKE states are not stored."""

    APPROVE = "APPROVE"
    REVOKE = "REVOKE"

    __str__ = str.__str__


ApprovalStateOrStr: TypeAlias = Annotated[ApprovalState | str, open_enum_validator(ApprovalState)]
