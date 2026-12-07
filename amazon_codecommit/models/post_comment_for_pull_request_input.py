from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .location import Location, LocationDict


class PostCommentForPullRequestInput(SdkBaseModel):
    pull_request_id: str = Field(alias="pullRequestId")
    """The system-generated ID of the pull request. To get this ID, use ListPullRequests."""

    repository_name: str = Field(alias="repositoryName")
    """The name of the repository where you want to post a comment on a pull request."""

    before_commit_id: str = Field(alias="beforeCommitId")
    """The full commit ID of the commit in the destination branch that was the tip of the branch at the time the pull
    request was created."""

    after_commit_id: str = Field(alias="afterCommitId")
    """The full commit ID of the commit in the source branch that is the current tip of the branch for the pull request
    when you post the comment."""

    location: Optional[Location] = UNSET
    content: str
    """The content of your comment on the change."""

    client_request_token: Optional[str] = Field(default=UNSET, alias="clientRequestToken")
    """A unique, client-generated idempotency token that, when provided in a request, ensures the request cannot be
    repeated with a changed parameter. If a request is received with the same parameters and a token is included, the
    request returns information about the initial request that used that token."""


class PostCommentForPullRequestInputDict(TypedDict):
    pull_request_id: str
    repository_name: str
    before_commit_id: str
    after_commit_id: str
    location: NotRequired[LocationDict]
    content: str
    client_request_token: NotRequired[str]
