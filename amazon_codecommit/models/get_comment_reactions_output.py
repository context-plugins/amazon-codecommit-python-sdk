from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .reaction_for_comment import ReactionForComment, ReactionForCommentDict


class GetCommentReactionsOutput(SdkBaseModel):
    reactions_for_comment: list[ReactionForComment] = Field(alias="reactionsForComment")
    """An array of reactions to the specified comment."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """An enumeration token that can be used in a request to return the next batch of the results."""


class GetCommentReactionsOutputDict(TypedDict):
    reactions_for_comment: list[ReactionForCommentDict]
    next_token: NotRequired[str]
