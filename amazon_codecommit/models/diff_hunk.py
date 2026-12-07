from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .diff_change import DiffChange, DiffChangeDict


class DiffHunk(SdkBaseModel):
    before_start_line: Optional[int] = Field(default=UNSET, alias="beforeStartLine")
    """The 1-based line number in the before blob where this hunk begins. When the hunk consists entirely of additions,
    beforeLineCount is 0."""

    before_line_count: Optional[int] = Field(default=UNSET, alias="beforeLineCount")
    """The number of lines from the before blob covered by this hunk, including any context lines."""

    after_start_line: Optional[int] = Field(default=UNSET, alias="afterStartLine")
    """The 1-based line number in the after blob where this hunk begins. When the hunk consists entirely of deletions,
    afterLineCount is 0."""

    after_line_count: Optional[int] = Field(default=UNSET, alias="afterLineCount")
    """The number of lines from the after blob covered by this hunk, including any context lines."""

    changes: Optional[list[DiffChange]] = UNSET
    """An ordered list of line-level changes that make up this hunk. Each entry indicates whether the line is unchanged
    context, an addition, or a deletion."""


class DiffHunkDict(TypedDict):
    before_start_line: NotRequired[int]
    before_line_count: NotRequired[int]
    after_start_line: NotRequired[int]
    after_line_count: NotRequired[int]
    changes: NotRequired[list[DiffChangeDict]]
