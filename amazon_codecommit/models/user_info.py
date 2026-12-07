from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UserInfo(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name of the user who made the specified commit."""

    email: Optional[str] = UNSET
    """The email address associated with the user who made the commit, if any."""

    date: Optional[str] = UNSET
    """The date when the specified commit was commited, in timestamp format with GMT offset."""


class UserInfoDict(TypedDict):
    name: NotRequired[str]
    email: NotRequired[str]
    date: NotRequired[str]
