from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .comment import Comment, CommentDict
from .location import Location, LocationDict


class CommentsForComparedCommit(SdkBaseModel):
    repository_name: Optional[str] = Field(default=UNSET, alias="repositoryName")
    """The name of the repository that contains the compared commits."""

    before_commit_id: Optional[str] = Field(default=UNSET, alias="beforeCommitId")
    """The full commit ID of the commit used to establish the before of the comparison."""

    after_commit_id: Optional[str] = Field(default=UNSET, alias="afterCommitId")
    """The full commit ID of the commit used to establish the after of the comparison."""

    before_blob_id: Optional[str] = Field(default=UNSET, alias="beforeBlobId")
    """The full blob ID of the commit used to establish the before of the comparison."""

    after_blob_id: Optional[str] = Field(default=UNSET, alias="afterBlobId")
    """The full blob ID of the commit used to establish the after of the comparison."""

    location: Optional[Location] = UNSET
    comments: Optional[list[Comment]] = UNSET
    """An array of comment objects. Each comment object contains information about a comment on the comparison between
    commits."""


class CommentsForComparedCommitDict(TypedDict):
    repository_name: NotRequired[str]
    before_commit_id: NotRequired[str]
    after_commit_id: NotRequired[str]
    before_blob_id: NotRequired[str]
    after_blob_id: NotRequired[str]
    location: NotRequired[LocationDict]
    comments: NotRequired[list[CommentDict]]
