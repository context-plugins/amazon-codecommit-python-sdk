from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .batch_describe_merge_conflicts_error import BatchDescribeMergeConflictsError, BatchDescribeMergeConflictsErrorDict
from .conflict import Conflict, ConflictDict


class BatchDescribeMergeConflictsOutput(SdkBaseModel):
    conflicts: list[Conflict]
    """A list of conflicts for each file, including the conflict metadata and the hunks of the differences between the
    files."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """An enumeration token that can be used in a request to return the next batch of the results."""

    errors: Optional[list[BatchDescribeMergeConflictsError]] = UNSET
    """A list of any errors returned while describing the merge conflicts for each file."""

    destination_commit_id: str = Field(alias="destinationCommitId")
    """The commit ID of the destination commit specifier that was used in the merge evaluation."""

    source_commit_id: str = Field(alias="sourceCommitId")
    """The commit ID of the source commit specifier that was used in the merge evaluation."""

    base_commit_id: Optional[str] = Field(default=UNSET, alias="baseCommitId")
    """The commit ID of the merge base."""


class BatchDescribeMergeConflictsOutputDict(TypedDict):
    conflicts: list[ConflictDict]
    next_token: NotRequired[str]
    errors: NotRequired[list[BatchDescribeMergeConflictsErrorDict]]
    destination_commit_id: str
    source_commit_id: str
    base_commit_id: NotRequired[str]
