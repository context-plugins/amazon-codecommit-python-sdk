from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .merge_hunk_detail import MergeHunkDetail, MergeHunkDetailDict


class MergeHunk(SdkBaseModel):
    is_conflict: Optional[bool] = Field(default=UNSET, alias="isConflict")
    """A Boolean value indicating whether a combination of hunks contains a conflict. Conflicts occur when the same file
    or the same lines in a file were modified in both the source and destination of a merge or pull request. Valid
    values include true, false, and null. True when the hunk represents a conflict and one or more files contains a line
    conflict. File mode conflicts in a merge do not set this to true."""

    source: Optional[MergeHunkDetail] = UNSET
    destination: Optional[MergeHunkDetail] = UNSET
    base: Optional[MergeHunkDetail] = UNSET


class MergeHunkDict(TypedDict):
    is_conflict: NotRequired[bool]
    source: NotRequired[MergeHunkDetailDict]
    destination: NotRequired[MergeHunkDetailDict]
    base: NotRequired[MergeHunkDetailDict]
