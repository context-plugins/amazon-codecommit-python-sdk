from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .merge_metadata import MergeMetadata, MergeMetadataDict


class PullRequestMergedStateChangedEventMetadata(SdkBaseModel):
    repository_name: Optional[str] = Field(default=UNSET, alias="repositoryName")
    """The name of the repository where the pull request was created."""

    destination_reference: Optional[str] = Field(default=UNSET, alias="destinationReference")
    """The name of the branch that the pull request is merged into."""

    merge_metadata: Optional[MergeMetadata] = Field(default=UNSET, alias="mergeMetadata")


class PullRequestMergedStateChangedEventMetadataDict(TypedDict):
    repository_name: NotRequired[str]
    destination_reference: NotRequired[str]
    merge_metadata: NotRequired[MergeMetadataDict]
