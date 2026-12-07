from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.file_mode_set_file_mode_entry import FileModeSetFileModeEntryOrStr


class SetFileModeEntry(SdkBaseModel):
    file_path: str = Field(alias="filePath")
    """The full path to the file, including the name of the file."""

    file_mode: FileModeSetFileModeEntryOrStr = Field(alias="fileMode")
    """The file mode for the file."""


class SetFileModeEntryDict(TypedDict):
    file_path: str
    file_mode: FileModeSetFileModeEntryOrStr
