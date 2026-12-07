from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PullRequestSourceReferenceUpdatedEventMetadata(SdkBaseModel):
    repository_name: Optional[str] = Field(default=UNSET, alias="repositoryName")
    """The name of the repository where the pull request was updated."""

    before_commit_id: Optional[str] = Field(default=UNSET, alias="beforeCommitId")
    """The full commit ID of the commit in the destination branch that was the tip of the branch at the time the pull
    request was updated."""

    after_commit_id: Optional[str] = Field(default=UNSET, alias="afterCommitId")
    """The full commit ID of the commit in the source branch that was the tip of the branch at the time the pull request
    was updated."""

    merge_base: Optional[str] = Field(default=UNSET, alias="mergeBase")
    """The commit ID of the most recent commit that the source branch and the destination branch have in common."""


class PullRequestSourceReferenceUpdatedEventMetadataDict(TypedDict):
    repository_name: NotRequired[str]
    before_commit_id: NotRequired[str]
    after_commit_id: NotRequired[str]
    merge_base: NotRequired[str]
