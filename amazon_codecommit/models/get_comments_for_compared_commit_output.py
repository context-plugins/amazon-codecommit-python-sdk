from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .comments_for_compared_commit import CommentsForComparedCommit, CommentsForComparedCommitDict


class GetCommentsForComparedCommitOutput(SdkBaseModel):
    comments_for_compared_commit_data: Optional[list[CommentsForComparedCommit]] = Field(
        default=UNSET, alias="commentsForComparedCommitData"
    )
    """A list of comment objects on the compared commit."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """An enumeration token that can be used in a request to return the next batch of the results."""


class GetCommentsForComparedCommitOutputDict(TypedDict):
    comments_for_compared_commit_data: NotRequired[list[CommentsForComparedCommitDict]]
    next_token: NotRequired[str]
