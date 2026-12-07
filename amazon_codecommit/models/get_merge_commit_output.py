from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetMergeCommitOutput(SdkBaseModel):
    source_commit_id: Optional[str] = Field(default=UNSET, alias="sourceCommitId")
    """The commit ID of the source commit specifier that was used in the merge evaluation."""

    destination_commit_id: Optional[str] = Field(default=UNSET, alias="destinationCommitId")
    """The commit ID of the destination commit specifier that was used in the merge evaluation."""

    base_commit_id: Optional[str] = Field(default=UNSET, alias="baseCommitId")
    """The commit ID of the merge base."""

    merged_commit_id: Optional[str] = Field(default=UNSET, alias="mergedCommitId")
    """The commit ID for the merge commit created when the source branch was merged into the destination branch. If the
    fast-forward merge strategy was used, there is no merge commit."""


class GetMergeCommitOutputDict(TypedDict):
    source_commit_id: NotRequired[str]
    destination_commit_id: NotRequired[str]
    base_commit_id: NotRequired[str]
    merged_commit_id: NotRequired[str]
