from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .pull_request_event import PullRequestEvent, PullRequestEventDict


class DescribePullRequestEventsOutput(SdkBaseModel):
    pull_request_events: list[PullRequestEvent] = Field(alias="pullRequestEvents")
    """Information about the pull request events."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """An enumeration token that can be used in a request to return the next batch of the results."""


class DescribePullRequestEventsOutputDict(TypedDict):
    pull_request_events: list[PullRequestEventDict]
    next_token: NotRequired[str]
