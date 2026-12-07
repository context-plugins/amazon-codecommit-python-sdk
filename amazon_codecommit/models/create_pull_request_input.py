from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .target import Target, TargetDict


class CreatePullRequestInput(SdkBaseModel):
    title: str
    """The title of the pull request. This title is used to identify the pull request to other users in the
    repository."""

    description: Optional[str] = UNSET
    """A description of the pull request."""

    targets: list[Target]
    """The targets for the pull request, including the source of the code to be reviewed (the source branch) and the
    destination where the creator of the pull request intends the code to be merged after the pull request is closed
    (the destination branch)."""

    client_request_token: Optional[str] = Field(default=UNSET, alias="clientRequestToken")
    """A unique, client-generated idempotency token that, when provided in a request, ensures the request cannot be
    repeated with a changed parameter. If a request is received with the same parameters and a token is included, the
    request returns information about the initial request that used that token. The Amazon Web ServicesSDKs prepopulate
    client request tokens. If you are using an Amazon Web ServicesSDK, an idempotency token is created for you."""


class CreatePullRequestInputDict(TypedDict):
    title: str
    description: NotRequired[str]
    targets: list[TargetDict]
    client_request_token: NotRequired[str]
