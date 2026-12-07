from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetCommentInput(SdkBaseModel):
    comment_id: str = Field(alias="commentId")
    """The unique, system-generated ID of the comment. To get this ID, use GetCommentsForComparedCommit or
    GetCommentsForPullRequest."""


class GetCommentInputDict(TypedDict):
    comment_id: str
