from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.pull_request_status_update_pull_request_status_input import (
    PullRequestStatusUpdatePullRequestStatusInputOrStr,
)


class UpdatePullRequestStatusInput(SdkBaseModel):
    pull_request_id: str = Field(alias="pullRequestId")
    """The system-generated ID of the pull request. To get this ID, use ListPullRequests."""

    pull_request_status: PullRequestStatusUpdatePullRequestStatusInputOrStr = Field(alias="pullRequestStatus")
    """The status of the pull request. The only valid operations are to update the status from OPEN to OPEN, OPEN to
    CLOSED or from CLOSED to CLOSED."""


class UpdatePullRequestStatusInputDict(TypedDict):
    pull_request_id: str
    pull_request_status: PullRequestStatusUpdatePullRequestStatusInputOrStr
