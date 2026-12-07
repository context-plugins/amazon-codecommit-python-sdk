from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetPullRequestOverrideStateOutput(SdkBaseModel):
    overridden: Optional[bool] = UNSET
    """A Boolean value that indicates whether a pull request has had its rules set aside (TRUE) or whether all approval
    rules still apply (FALSE)."""

    overrider: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the user or identity that overrode the rules and their requirements for the
    pull request."""


class GetPullRequestOverrideStateOutputDict(TypedDict):
    overridden: NotRequired[bool]
    overrider: NotRequired[str]
