from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UpdateCommentInput(SdkBaseModel):
    comment_id: str = Field(alias="commentId")
    """The system-generated ID of the comment you want to update. To get this ID, use GetCommentsForComparedCommit or
    GetCommentsForPullRequest."""

    content: str
    """The updated content to replace the existing content of the comment."""


class UpdateCommentInputDict(TypedDict):
    comment_id: str
    content: str
