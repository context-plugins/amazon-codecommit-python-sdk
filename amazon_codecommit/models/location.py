from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.relative_file_version import RelativeFileVersionOrStr


class Location(SdkBaseModel):
    file_path: Optional[str] = Field(default=UNSET, alias="filePath")
    """The name of the file being compared, including its extension and subdirectory, if any."""

    file_position: Optional[int] = Field(default=UNSET, alias="filePosition")
    """The position of a change in a compared file, in line number format."""

    relative_file_version: Optional[RelativeFileVersionOrStr] = Field(default=UNSET, alias="relativeFileVersion")
    """In a comparison of commits or a pull request, whether the change is in the before or after of that comparison."""


class LocationDict(TypedDict):
    file_path: NotRequired[str]
    file_position: NotRequired[int]
    relative_file_version: NotRequired[RelativeFileVersionOrStr]
