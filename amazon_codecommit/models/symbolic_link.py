from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.file_mode_symbolic_link import FileModeSymbolicLinkOrStr


class SymbolicLink(SdkBaseModel):
    blob_id: Optional[str] = Field(default=UNSET, alias="blobId")
    """The blob ID that contains the information about the symbolic link."""

    absolute_path: Optional[str] = Field(default=UNSET, alias="absolutePath")
    """The fully qualified path to the folder that contains the symbolic link."""

    relative_path: Optional[str] = Field(default=UNSET, alias="relativePath")
    """The relative path of the symbolic link from the folder where the query originated."""

    file_mode: Optional[FileModeSymbolicLinkOrStr] = Field(default=UNSET, alias="fileMode")
    """The file mode permissions of the blob that cotains information about the symbolic link."""


class SymbolicLinkDict(TypedDict):
    blob_id: NotRequired[str]
    absolute_path: NotRequired[str]
    relative_path: NotRequired[str]
    file_mode: NotRequired[FileModeSymbolicLinkOrStr]
