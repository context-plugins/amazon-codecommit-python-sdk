from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .comment import Comment, CommentDict
from .location import Location, LocationDict


class CommentsForPullRequest(SdkBaseModel):
    pull_request_id: Optional[str] = Field(default=UNSET, alias="pullRequestId")
    """The system-generated ID of the pull request."""

    repository_name: Optional[str] = Field(default=UNSET, alias="repositoryName")
    """The name of the repository that contains the pull request."""

    before_commit_id: Optional[str] = Field(default=UNSET, alias="beforeCommitId")
    """The full commit ID of the commit that was the tip of the destination branch when the pull request was created.
    This commit is superceded by the after commit in the source branch when and if you merge the source branch into the
    destination branch."""

    after_commit_id: Optional[str] = Field(default=UNSET, alias="afterCommitId")
    """The full commit ID of the commit that was the tip of the source branch at the time the comment was made."""

    before_blob_id: Optional[str] = Field(default=UNSET, alias="beforeBlobId")
    """The full blob ID of the file on which you want to comment on the destination commit."""

    after_blob_id: Optional[str] = Field(default=UNSET, alias="afterBlobId")
    """The full blob ID of the file on which you want to comment on the source commit."""

    location: Optional[Location] = UNSET
    comments: Optional[list[Comment]] = UNSET
    """An array of comment objects. Each comment object contains information about a comment on the pull request."""


class CommentsForPullRequestDict(TypedDict):
    pull_request_id: NotRequired[str]
    repository_name: NotRequired[str]
    before_commit_id: NotRequired[str]
    after_commit_id: NotRequired[str]
    before_blob_id: NotRequired[str]
    after_blob_id: NotRequired[str]
    location: NotRequired[LocationDict]
    comments: NotRequired[list[CommentDict]]
