from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .comment import Comment, CommentDict


class UpdateCommentOutput(SdkBaseModel):
    comment: Optional[Comment] = UNSET


class UpdateCommentOutputDict(TypedDict):
    comment: NotRequired[CommentDict]
