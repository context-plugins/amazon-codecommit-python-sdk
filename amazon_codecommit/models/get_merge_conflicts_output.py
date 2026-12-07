from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .conflict_metadata import ConflictMetadata, ConflictMetadataDict


class GetMergeConflictsOutput(SdkBaseModel):
    mergeable: bool
    """A Boolean value that indicates whether the code is mergeable by the specified merge option."""

    destination_commit_id: str = Field(alias="destinationCommitId")
    """The commit ID of the destination commit specifier that was used in the merge evaluation."""

    source_commit_id: str = Field(alias="sourceCommitId")
    """The commit ID of the source commit specifier that was used in the merge evaluation."""

    base_commit_id: Optional[str] = Field(default=UNSET, alias="baseCommitId")
    """The commit ID of the merge base."""

    conflict_metadata_list: list[ConflictMetadata] = Field(alias="conflictMetadataList")
    """A list of metadata for any conflicting files. If the specified merge strategy is FAST_FORWARD_MERGE, this list is
    always empty."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """An enumeration token that can be used in a request to return the next batch of the results."""


class GetMergeConflictsOutputDict(TypedDict):
    mergeable: bool
    destination_commit_id: str
    source_commit_id: str
    base_commit_id: NotRequired[str]
    conflict_metadata_list: list[ConflictMetadataDict]
    next_token: NotRequired[str]
