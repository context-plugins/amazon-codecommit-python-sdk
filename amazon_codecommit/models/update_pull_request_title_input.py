from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UpdatePullRequestTitleInput(SdkBaseModel):
    pull_request_id: str = Field(alias="pullRequestId")
    """The system-generated ID of the pull request. To get this ID, use ListPullRequests."""

    title: str
    """The updated title of the pull request. This replaces the existing title."""


class UpdatePullRequestTitleInputDict(TypedDict):
    pull_request_id: str
    title: str
