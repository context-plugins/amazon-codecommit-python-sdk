from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteFileEntry(SdkBaseModel):
    file_path: str = Field(alias="filePath")
    """The full path of the file to be deleted, including the name of the file."""


class DeleteFileEntryDict(TypedDict):
    file_path: str
