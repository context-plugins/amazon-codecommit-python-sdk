from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PullRequestCreatedEventMetadata(SdkBaseModel):
    repository_name: Optional[str] = Field(default=UNSET, alias="repositoryName")
    """The name of the repository where the pull request was created."""

    source_commit_id: Optional[str] = Field(default=UNSET, alias="sourceCommitId")
    """The commit ID on the source branch used when the pull request was created."""

    destination_commit_id: Optional[str] = Field(default=UNSET, alias="destinationCommitId")
    """The commit ID of the tip of the branch specified as the destination branch when the pull request was created."""

    merge_base: Optional[str] = Field(default=UNSET, alias="mergeBase")
    """The commit ID of the most recent commit that the source branch and the destination branch have in common."""


class PullRequestCreatedEventMetadataDict(TypedDict):
    repository_name: NotRequired[str]
    source_commit_id: NotRequired[str]
    destination_commit_id: NotRequired[str]
    merge_base: NotRequired[str]
