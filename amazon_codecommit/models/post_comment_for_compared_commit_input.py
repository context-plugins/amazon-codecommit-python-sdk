from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .location import Location, LocationDict


class PostCommentForComparedCommitInput(SdkBaseModel):
    repository_name: str = Field(alias="repositoryName")
    """The name of the repository where you want to post a comment on the comparison between commits."""

    before_commit_id: Optional[str] = Field(default=UNSET, alias="beforeCommitId")
    """To establish the directionality of the comparison, the full commit ID of the before commit. Required for
    commenting on any commit unless that commit is the initial commit."""

    after_commit_id: str = Field(alias="afterCommitId")
    """To establish the directionality of the comparison, the full commit ID of the after commit."""

    location: Optional[Location] = UNSET
    content: str
    """The content of the comment you want to make."""

    client_request_token: Optional[str] = Field(default=UNSET, alias="clientRequestToken")
    """A unique, client-generated idempotency token that, when provided in a request, ensures the request cannot be
    repeated with a changed parameter. If a request is received with the same parameters and a token is included, the
    request returns information about the initial request that used that token."""


class PostCommentForComparedCommitInputDict(TypedDict):
    repository_name: str
    before_commit_id: NotRequired[str]
    after_commit_id: str
    location: NotRequired[LocationDict]
    content: str
    client_request_token: NotRequired[str]
