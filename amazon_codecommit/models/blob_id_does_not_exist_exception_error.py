from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BlobIdDoesNotExistExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET
    """Any message associated with the exception."""


class BlobIdDoesNotExistExceptionErrorDict(TypedDict):
    message: NotRequired[str]
