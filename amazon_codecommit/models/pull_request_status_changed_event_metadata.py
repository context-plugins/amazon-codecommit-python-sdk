from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.pull_request_status import PullRequestStatusOrStr


class PullRequestStatusChangedEventMetadata(SdkBaseModel):
    pull_request_status: Optional[PullRequestStatusOrStr] = Field(default=UNSET, alias="pullRequestStatus")
    """The changed status of the pull request."""


class PullRequestStatusChangedEventMetadataDict(TypedDict):
    pull_request_status: NotRequired[PullRequestStatusOrStr]
