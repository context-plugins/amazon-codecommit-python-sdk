from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .merge_metadata import MergeMetadata, MergeMetadataDict


class PullRequestTarget(SdkBaseModel):
    repository_name: Optional[str] = Field(default=UNSET, alias="repositoryName")
    """The name of the repository that contains the pull request source and destination branches."""

    source_reference: Optional[str] = Field(default=UNSET, alias="sourceReference")
    """The branch of the repository that contains the changes for the pull request. Also known as the source branch."""

    destination_reference: Optional[str] = Field(default=UNSET, alias="destinationReference")
    """The branch of the repository where the pull request changes are merged. Also known as the destination branch."""

    destination_commit: Optional[str] = Field(default=UNSET, alias="destinationCommit")
    """The full commit ID that is the tip of the destination branch. This is the commit where the pull request was or
    will be merged."""

    source_commit: Optional[str] = Field(default=UNSET, alias="sourceCommit")
    """The full commit ID of the tip of the source branch used to create the pull request. If the pull request branch is
    updated by a push while the pull request is open, the commit ID changes to reflect the new tip of the branch."""

    merge_base: Optional[str] = Field(default=UNSET, alias="mergeBase")
    """The commit ID of the most recent commit that the source branch and the destination branch have in common."""

    merge_metadata: Optional[MergeMetadata] = Field(default=UNSET, alias="mergeMetadata")


class PullRequestTargetDict(TypedDict):
    repository_name: NotRequired[str]
    source_reference: NotRequired[str]
    destination_reference: NotRequired[str]
    destination_commit: NotRequired[str]
    source_commit: NotRequired[str]
    merge_base: NotRequired[str]
    merge_metadata: NotRequired[MergeMetadataDict]
