from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.file_mode import FileModeOrStr
from .source_file_specifier import SourceFileSpecifier, SourceFileSpecifierDict


class PutFileEntry(SdkBaseModel):
    file_path: str = Field(alias="filePath")
    """The full path to the file in the repository, including the name of the file."""

    file_mode: Optional[FileModeOrStr] = Field(default=UNSET, alias="fileMode")
    """The extrapolated file mode permissions for the file. Valid values include EXECUTABLE and NORMAL."""

    file_content: Optional[str] = Field(default=UNSET, alias="fileContent")
    """The content of the file, if a source file is not specified."""

    source_file: Optional[SourceFileSpecifier] = Field(default=UNSET, alias="sourceFile")


class PutFileEntryDict(TypedDict):
    file_path: str
    file_mode: NotRequired[FileModeOrStr]
    file_content: NotRequired[str]
    source_file: NotRequired[SourceFileSpecifierDict]
