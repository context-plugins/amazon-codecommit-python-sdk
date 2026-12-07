from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.file_mode import FileModeOrStr


class FileMetadata(SdkBaseModel):
    absolute_path: Optional[str] = Field(default=UNSET, alias="absolutePath")
    """The full path to the file to be added or updated, including the name of the file."""

    blob_id: Optional[str] = Field(default=UNSET, alias="blobId")
    """The blob ID that contains the file information."""

    file_mode: Optional[FileModeOrStr] = Field(default=UNSET, alias="fileMode")
    """The extrapolated file mode permissions for the file. Valid values include EXECUTABLE and NORMAL."""


class FileMetadataDict(TypedDict):
    absolute_path: NotRequired[str]
    blob_id: NotRequired[str]
    file_mode: NotRequired[FileModeOrStr]
