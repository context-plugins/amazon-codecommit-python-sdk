from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetPullRequestApprovalStatesInput(SdkBaseModel):
    pull_request_id: str = Field(alias="pullRequestId")
    """The system-generated ID for the pull request."""

    revision_id: str = Field(alias="revisionId")
    """The system-generated ID for the pull request revision."""


class GetPullRequestApprovalStatesInputDict(TypedDict):
    pull_request_id: str
    revision_id: str
