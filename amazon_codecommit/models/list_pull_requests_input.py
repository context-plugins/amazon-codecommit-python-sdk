from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.pull_request_status_list_pull_requests_input import PullRequestStatusListPullRequestsInputOrStr


class ListPullRequestsInput(SdkBaseModel):
    repository_name: str = Field(alias="repositoryName")
    """The name of the repository for which you want to list pull requests."""

    author_arn: Optional[str] = Field(default=UNSET, alias="authorArn")
    """Optional. The Amazon Resource Name (ARN) of the user who created the pull request. If used, this filters the
    results to pull requests created by that user."""

    pull_request_status: Optional[PullRequestStatusListPullRequestsInputOrStr] = Field(
        default=UNSET, alias="pullRequestStatus"
    )
    """Optional. The status of the pull request. If used, this refines the results to the pull requests that match the
    specified status."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """An enumeration token that, when provided in a request, returns the next batch of the results."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """A non-zero, non-negative integer used to limit the number of returned results."""


class ListPullRequestsInputDict(TypedDict):
    repository_name: str
    author_arn: NotRequired[str]
    pull_request_status: NotRequired[PullRequestStatusListPullRequestsInputOrStr]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
