from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.pull_request_event_type import PullRequestEventTypeOrStr


class DescribePullRequestEventsInput(SdkBaseModel):
    pull_request_id: str = Field(alias="pullRequestId")
    """The system-generated ID of the pull request. To get this ID, use ListPullRequests."""

    pull_request_event_type: Optional[PullRequestEventTypeOrStr] = Field(default=UNSET, alias="pullRequestEventType")
    """Optional. The pull request event type about which you want to return information."""

    actor_arn: Optional[str] = Field(default=UNSET, alias="actorArn")
    """The Amazon Resource Name (ARN) of the user whose actions resulted in the event. Examples include updating the
    pull request with more commits or changing the status of a pull request."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """An enumeration token that, when provided in a request, returns the next batch of the results."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """A non-zero, non-negative integer used to limit the number of returned results. The default is 100 events, which
    is also the maximum number of events that can be returned in a result."""


class DescribePullRequestEventsInputDict(TypedDict):
    pull_request_id: str
    pull_request_event_type: NotRequired[PullRequestEventTypeOrStr]
    actor_arn: NotRequired[str]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
