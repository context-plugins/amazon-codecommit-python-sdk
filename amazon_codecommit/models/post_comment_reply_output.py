from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .comment import Comment, CommentDict


class PostCommentReplyOutput(SdkBaseModel):
    comment: Optional[Comment] = UNSET


class PostCommentReplyOutputDict(TypedDict):
    comment: NotRequired[CommentDict]
