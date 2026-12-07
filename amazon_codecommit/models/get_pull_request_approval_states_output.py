from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .approval import Approval, ApprovalDict


class GetPullRequestApprovalStatesOutput(SdkBaseModel):
    approvals: Optional[list[Approval]] = UNSET
    """Information about users who have approved the pull request."""


class GetPullRequestApprovalStatesOutputDict(TypedDict):
    approvals: NotRequired[list[ApprovalDict]]
