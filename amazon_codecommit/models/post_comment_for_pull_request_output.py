from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .comment import Comment, CommentDict
from .location import Location, LocationDict


class PostCommentForPullRequestOutput(SdkBaseModel):
    repository_name: Optional[str] = Field(default=UNSET, alias="repositoryName")
    """The name of the repository where you posted a comment on a pull request."""

    pull_request_id: Optional[str] = Field(default=UNSET, alias="pullRequestId")
    """The system-generated ID of the pull request."""

    before_commit_id: Optional[str] = Field(default=UNSET, alias="beforeCommitId")
    """The full commit ID of the commit in the source branch used to create the pull request, or in the case of an
    updated pull request, the full commit ID of the commit used to update the pull request."""

    after_commit_id: Optional[str] = Field(default=UNSET, alias="afterCommitId")
    """The full commit ID of the commit in the destination branch where the pull request is merged."""

    before_blob_id: Optional[str] = Field(default=UNSET, alias="beforeBlobId")
    """In the directionality of the pull request, the blob ID of the before blob."""

    after_blob_id: Optional[str] = Field(default=UNSET, alias="afterBlobId")
    """In the directionality of the pull request, the blob ID of the after blob."""

    location: Optional[Location] = UNSET
    comment: Optional[Comment] = UNSET


class PostCommentForPullRequestOutputDict(TypedDict):
    repository_name: NotRequired[str]
    pull_request_id: NotRequired[str]
    before_commit_id: NotRequired[str]
    after_commit_id: NotRequired[str]
    before_blob_id: NotRequired[str]
    after_blob_id: NotRequired[str]
    location: NotRequired[LocationDict]
    comment: NotRequired[CommentDict]
