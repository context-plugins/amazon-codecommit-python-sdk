from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.approval_state import ApprovalStateOrStr


class Approval(SdkBaseModel):
    user_arn: Optional[str] = Field(default=UNSET, alias="userArn")
    """The Amazon Resource Name (ARN) of the user."""

    approval_state: Optional[ApprovalStateOrStr] = Field(default=UNSET, alias="approvalState")
    """The state of the approval, APPROVE or REVOKE. REVOKE states are not stored."""


class ApprovalDict(TypedDict):
    user_arn: NotRequired[str]
    approval_state: NotRequired[ApprovalStateOrStr]
