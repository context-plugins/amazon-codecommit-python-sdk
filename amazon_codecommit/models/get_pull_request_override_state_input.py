from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetPullRequestOverrideStateInput(SdkBaseModel):
    pull_request_id: str = Field(alias="pullRequestId")
    """The ID of the pull request for which you want to get information about whether approval rules have been set aside
    (overridden)."""

    revision_id: str = Field(alias="revisionId")
    """The system-generated ID of the revision for the pull request. To retrieve the most recent revision ID, use
    GetPullRequest."""


class GetPullRequestOverrideStateInputDict(TypedDict):
    pull_request_id: str
    revision_id: str
