from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .conflict_metadata import ConflictMetadata, ConflictMetadataDict
from .merge_hunk import MergeHunk, MergeHunkDict


class Conflict(SdkBaseModel):
    conflict_metadata: Optional[ConflictMetadata] = Field(default=UNSET, alias="conflictMetadata")
    merge_hunks: Optional[list[MergeHunk]] = Field(default=UNSET, alias="mergeHunks")
    """A list of hunks that contain the differences between files or lines causing the conflict."""


class ConflictDict(TypedDict):
    conflict_metadata: NotRequired[ConflictMetadataDict]
    merge_hunks: NotRequired[list[MergeHunkDict]]
