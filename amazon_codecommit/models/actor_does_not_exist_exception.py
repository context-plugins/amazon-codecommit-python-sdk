from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActorDoesNotExistException(SdkBaseModel):
    message: Optional[str] = UNSET
    """Any message associated with the exception."""


class ActorDoesNotExistExceptionDict(TypedDict):
    message: NotRequired[str]
