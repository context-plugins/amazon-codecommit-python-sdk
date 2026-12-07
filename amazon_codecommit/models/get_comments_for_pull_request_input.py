from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetCommentsForPullRequestInput(SdkBaseModel):
    pull_request_id: str = Field(alias="pullRequestId")
    """The system-generated ID of the pull request. To get this ID, use ListPullRequests."""

    repository_name: Optional[str] = Field(default=UNSET, alias="repositoryName")
    """The name of the repository that contains the pull request. Requirement is conditional: repositoryName must be
    specified when beforeCommitId and afterCommitId are included."""

    before_commit_id: Optional[str] = Field(default=UNSET, alias="beforeCommitId")
    """The full commit ID of the commit in the destination branch that was the tip of the branch at the time the pull
    request was created. Requirement is conditional: beforeCommitId must be specified when repositoryName is
    included."""

    after_commit_id: Optional[str] = Field(default=UNSET, alias="afterCommitId")
    """The full commit ID of the commit in the source branch that was the tip of the branch at the time the comment was
    made. Requirement is conditional: afterCommitId must be specified when repositoryName is included."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """An enumeration token that, when provided in a request, returns the next batch of the results."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """A non-zero, non-negative integer used to limit the number of returned results. The default is 100 comments. You
    can return up to 500 comments with a single request."""


class GetCommentsForPullRequestInputDict(TypedDict):
    pull_request_id: str
    repository_name: NotRequired[str]
    before_commit_id: NotRequired[str]
    after_commit_id: NotRequired[str]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
