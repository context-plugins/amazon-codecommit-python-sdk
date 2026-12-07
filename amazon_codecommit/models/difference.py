from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .blob_metadata import BlobMetadata, BlobMetadataDict
from .enums.change_type import ChangeTypeOrStr


class Difference(SdkBaseModel):
    before_blob: Optional[BlobMetadata] = Field(default=UNSET, alias="beforeBlob")
    after_blob: Optional[BlobMetadata] = Field(default=UNSET, alias="afterBlob")
    change_type: Optional[ChangeTypeOrStr] = Field(default=UNSET, alias="changeType")
    """Whether the change type of the difference is an addition (A), deletion (D), or modification (M)."""


class DifferenceDict(TypedDict):
    before_blob: NotRequired[BlobMetadataDict]
    after_blob: NotRequired[BlobMetadataDict]
    change_type: NotRequired[ChangeTypeOrStr]
