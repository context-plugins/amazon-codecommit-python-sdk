from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SourceFileSpecifier(SdkBaseModel):
    file_path: str = Field(alias="filePath")
    """The full path to the file, including the name of the file."""

    is_move: Optional[bool] = Field(default=UNSET, alias="isMove")
    """Whether to remove the source file from the parent commit."""


class SourceFileSpecifierDict(TypedDict):
    file_path: str
    is_move: NotRequired[bool]
