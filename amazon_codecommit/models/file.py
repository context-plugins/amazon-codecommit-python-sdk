from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.file_mode_file import FileModeFileOrStr


class File(SdkBaseModel):
    blob_id: Optional[str] = Field(default=UNSET, alias="blobId")
    """The blob ID that contains the file information."""

    absolute_path: Optional[str] = Field(default=UNSET, alias="absolutePath")
    """The fully qualified path to the file in the repository."""

    relative_path: Optional[str] = Field(default=UNSET, alias="relativePath")
    """The relative path of the file from the folder where the query originated."""

    file_mode: Optional[FileModeFileOrStr] = Field(default=UNSET, alias="fileMode")
    """The extrapolated file mode permissions for the file. Valid values include EXECUTABLE and NORMAL."""


class FileDict(TypedDict):
    blob_id: NotRequired[str]
    absolute_path: NotRequired[str]
    relative_path: NotRequired[str]
    file_mode: NotRequired[FileModeFileOrStr]
