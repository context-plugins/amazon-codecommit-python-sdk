from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListPullRequestsOutput(SdkBaseModel):
    pull_request_ids: list[str] = Field(alias="pullRequestIds")
    """The system-generated IDs of the pull requests."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """An enumeration token that allows the operation to batch the next results of the operation."""


class ListPullRequestsOutputDict(TypedDict):
    pull_request_ids: list[str]
    next_token: NotRequired[str]
