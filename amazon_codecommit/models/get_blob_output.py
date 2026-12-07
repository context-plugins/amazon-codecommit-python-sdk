from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetBlobOutput(SdkBaseModel):
    content: str
    """The content of the blob, usually a file."""


class GetBlobOutputDict(TypedDict):
    content: str
