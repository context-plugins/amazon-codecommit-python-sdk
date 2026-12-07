from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetCommentReactionsInput(SdkBaseModel):
    comment_id: str = Field(alias="commentId")
    """The ID of the comment for which you want to get reactions information."""

    reaction_user_arn: Optional[str] = Field(default=UNSET, alias="reactionUserArn")
    """Optional. The Amazon Resource Name (ARN) of the user or identity for which you want to get reaction
    information."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """An enumeration token that, when provided in a request, returns the next batch of the results."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """A non-zero, non-negative integer used to limit the number of returned results. The default is the same as the
    allowed maximum, 1,000."""


class GetCommentReactionsInputDict(TypedDict):
    comment_id: str
    reaction_user_arn: NotRequired[str]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
