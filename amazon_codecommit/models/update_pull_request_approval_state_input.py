from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.approval_state_update_pull_request_approval_state_input import (
    ApprovalStateUpdatePullRequestApprovalStateInputOrStr,
)


class UpdatePullRequestApprovalStateInput(SdkBaseModel):
    pull_request_id: str = Field(alias="pullRequestId")
    """The system-generated ID of the pull request."""

    revision_id: str = Field(alias="revisionId")
    """The system-generated ID of the revision."""

    approval_state: ApprovalStateUpdatePullRequestApprovalStateInputOrStr = Field(alias="approvalState")
    """The approval state to associate with the user on the pull request."""


class UpdatePullRequestApprovalStateInputDict(TypedDict):
    pull_request_id: str
    revision_id: str
    approval_state: ApprovalStateUpdatePullRequestApprovalStateInputOrStr
