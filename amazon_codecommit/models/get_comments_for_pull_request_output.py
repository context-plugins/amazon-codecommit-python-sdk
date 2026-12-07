from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .comments_for_pull_request import CommentsForPullRequest, CommentsForPullRequestDict


class GetCommentsForPullRequestOutput(SdkBaseModel):
    comments_for_pull_request_data: Optional[list[CommentsForPullRequest]] = Field(
        default=UNSET, alias="commentsForPullRequestData"
    )
    """An array of comment objects on the pull request."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """An enumeration token that can be used in a request to return the next batch of the results."""


class GetCommentsForPullRequestOutputDict(TypedDict):
    comments_for_pull_request_data: NotRequired[list[CommentsForPullRequestDict]]
    next_token: NotRequired[str]
