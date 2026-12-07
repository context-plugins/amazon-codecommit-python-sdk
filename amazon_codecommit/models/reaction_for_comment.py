from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .reaction_value_formats import ReactionValueFormats, ReactionValueFormatsDict


class ReactionForComment(SdkBaseModel):
    reaction: Optional[ReactionValueFormats] = UNSET
    reaction_users: Optional[list[str]] = Field(default=UNSET, alias="reactionUsers")
    """The Amazon Resource Names (ARNs) of users who have provided reactions to the comment."""

    reactions_from_deleted_users_count: Optional[int] = Field(default=UNSET, alias="reactionsFromDeletedUsersCount")
    """A numerical count of users who reacted with the specified emoji whose identities have been subsequently deleted
    from IAM. While these IAM users or roles no longer exist, the reactions might still appear in total reaction
    counts."""


class ReactionForCommentDict(TypedDict):
    reaction: NotRequired[ReactionValueFormatsDict]
    reaction_users: NotRequired[list[str]]
    reactions_from_deleted_users_count: NotRequired[int]
