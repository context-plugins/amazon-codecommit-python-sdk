from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class MergeHunkDetail(SdkBaseModel):
    start_line: Optional[int] = Field(default=UNSET, alias="startLine")
    """The start position of the hunk in the merge result."""

    end_line: Optional[int] = Field(default=UNSET, alias="endLine")
    """The end position of the hunk in the merge result."""

    hunk_content: Optional[str] = Field(default=UNSET, alias="hunkContent")
    """The base-64 encoded content of the hunk merged region that might contain a conflict."""


class MergeHunkDetailDict(TypedDict):
    start_line: NotRequired[int]
    end_line: NotRequired[int]
    hunk_content: NotRequired[str]
