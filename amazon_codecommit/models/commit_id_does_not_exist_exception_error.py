from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CommitIdDoesNotExistExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET
    """Any message associated with the exception."""


class CommitIdDoesNotExistExceptionErrorDict(TypedDict):
    message: NotRequired[str]
