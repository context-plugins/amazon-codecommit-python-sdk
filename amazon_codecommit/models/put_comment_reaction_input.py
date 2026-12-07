from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class PutCommentReactionInput(SdkBaseModel):
    comment_id: str = Field(alias="commentId")
    """The ID of the comment to which you want to add or update a reaction."""

    reaction_value: str = Field(alias="reactionValue")
    """The emoji reaction you want to add or update. To remove a reaction, provide a value of blank or null. You can
    also provide the value of none. For information about emoji reaction values supported in CodeCommit, see the
    CodeCommit User Guide."""


class PutCommentReactionInputDict(TypedDict):
    comment_id: str
    reaction_value: str
