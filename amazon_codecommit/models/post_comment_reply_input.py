from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PostCommentReplyInput(SdkBaseModel):
    in_reply_to: str = Field(alias="inReplyTo")
    """The system-generated ID of the comment to which you want to reply. To get this ID, use
    GetCommentsForComparedCommit or GetCommentsForPullRequest."""

    client_request_token: Optional[str] = Field(default=UNSET, alias="clientRequestToken")
    """A unique, client-generated idempotency token that, when provided in a request, ensures the request cannot be
    repeated with a changed parameter. If a request is received with the same parameters and a token is included, the
    request returns information about the initial request that used that token."""

    content: str
    """The contents of your reply to a comment."""


class PostCommentReplyInputDict(TypedDict):
    in_reply_to: str
    client_request_token: NotRequired[str]
    content: str
