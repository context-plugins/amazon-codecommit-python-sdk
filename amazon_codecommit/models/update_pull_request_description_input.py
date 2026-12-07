from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UpdatePullRequestDescriptionInput(SdkBaseModel):
    pull_request_id: str = Field(alias="pullRequestId")
    """The system-generated ID of the pull request. To get this ID, use ListPullRequests."""

    description: str
    """The updated content of the description for the pull request. This content replaces the existing description."""


class UpdatePullRequestDescriptionInputDict(TypedDict):
    pull_request_id: str
    description: str
