from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .conflict_metadata import ConflictMetadata, ConflictMetadataDict
from .merge_hunk import MergeHunk, MergeHunkDict


class DescribeMergeConflictsOutput(SdkBaseModel):
    conflict_metadata: ConflictMetadata = Field(alias="conflictMetadata")
    merge_hunks: list[MergeHunk] = Field(alias="mergeHunks")
    """A list of merge hunks of the differences between the files or lines."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """An enumeration token that can be used in a request to return the next batch of the results."""

    destination_commit_id: str = Field(alias="destinationCommitId")
    """The commit ID of the destination commit specifier that was used in the merge evaluation."""

    source_commit_id: str = Field(alias="sourceCommitId")
    """The commit ID of the source commit specifier that was used in the merge evaluation."""

    base_commit_id: Optional[str] = Field(default=UNSET, alias="baseCommitId")
    """The commit ID of the merge base."""


class DescribeMergeConflictsOutputDict(TypedDict):
    conflict_metadata: ConflictMetadataDict
    merge_hunks: list[MergeHunkDict]
    next_token: NotRequired[str]
    destination_commit_id: str
    source_commit_id: str
    base_commit_id: NotRequired[str]
