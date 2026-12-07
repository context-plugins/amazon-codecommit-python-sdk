from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class Comment(SdkBaseModel):
    comment_id: Optional[str] = Field(default=UNSET, alias="commentId")
    """The system-generated comment ID."""

    content: Optional[str] = UNSET
    """The content of the comment."""

    in_reply_to: Optional[str] = Field(default=UNSET, alias="inReplyTo")
    """The ID of the comment for which this comment is a reply, if any."""

    creation_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="creationDate")
    """The date and time the comment was created, in timestamp format."""

    last_modified_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastModifiedDate")
    """The date and time the comment was most recently modified, in timestamp format."""

    author_arn: Optional[str] = Field(default=UNSET, alias="authorArn")
    """The Amazon Resource Name (ARN) of the person who posted the comment."""

    deleted: Optional[bool] = UNSET
    """A Boolean value indicating whether the comment has been deleted."""

    client_request_token: Optional[str] = Field(default=UNSET, alias="clientRequestToken")
    """A unique, client-generated idempotency token that, when provided in a request, ensures the request cannot be
    repeated with a changed parameter. If a request is received with the same parameters and a token is included, the
    request returns information about the initial request that used that token."""

    caller_reactions: Optional[list[str]] = Field(default=UNSET, alias="callerReactions")
    """The emoji reactions to a comment, if any, submitted by the user whose credentials are associated with the call to
    the API."""

    reaction_counts: Optional[dict[str, int]] = Field(default=UNSET, alias="reactionCounts")
    """A string to integer map that represents the number of individual users who have responded to a comment with the
    specified reactions."""


class CommentDict(TypedDict):
    comment_id: NotRequired[str]
    content: NotRequired[str]
    in_reply_to: NotRequired[str]
    creation_date: NotRequired[RFC3339DateTime]
    last_modified_date: NotRequired[RFC3339DateTime]
    author_arn: NotRequired[str]
    deleted: NotRequired[bool]
    client_request_token: NotRequired[str]
    caller_reactions: NotRequired[list[str]]
    reaction_counts: NotRequired[dict[str, int]]
