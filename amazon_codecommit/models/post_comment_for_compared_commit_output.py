from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .comment import Comment, CommentDict
from .location import Location, LocationDict


class PostCommentForComparedCommitOutput(SdkBaseModel):
    repository_name: Optional[str] = Field(default=UNSET, alias="repositoryName")
    """The name of the repository where you posted a comment on the comparison between commits."""

    before_commit_id: Optional[str] = Field(default=UNSET, alias="beforeCommitId")
    """In the directionality you established, the full commit ID of the before commit."""

    after_commit_id: Optional[str] = Field(default=UNSET, alias="afterCommitId")
    """In the directionality you established, the full commit ID of the after commit."""

    before_blob_id: Optional[str] = Field(default=UNSET, alias="beforeBlobId")
    """In the directionality you established, the blob ID of the before blob."""

    after_blob_id: Optional[str] = Field(default=UNSET, alias="afterBlobId")
    """In the directionality you established, the blob ID of the after blob."""

    location: Optional[Location] = UNSET
    comment: Optional[Comment] = UNSET


class PostCommentForComparedCommitOutputDict(TypedDict):
    repository_name: NotRequired[str]
    before_commit_id: NotRequired[str]
    after_commit_id: NotRequired[str]
    before_blob_id: NotRequired[str]
    after_blob_id: NotRequired[str]
    location: NotRequired[LocationDict]
    comment: NotRequired[CommentDict]
