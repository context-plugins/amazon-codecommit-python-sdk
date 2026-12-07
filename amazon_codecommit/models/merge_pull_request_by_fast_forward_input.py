from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class MergePullRequestByFastForwardInput(SdkBaseModel):
    pull_request_id: str = Field(alias="pullRequestId")
    """The system-generated ID of the pull request. To get this ID, use ListPullRequests."""

    repository_name: str = Field(alias="repositoryName")
    """The name of the repository where the pull request was created."""

    source_commit_id: Optional[str] = Field(default=UNSET, alias="sourceCommitId")
    """The full commit ID of the original or updated commit in the pull request source branch. Pass this value if you
    want an exception thrown if the current commit ID of the tip of the source branch does not match this commit ID."""


class MergePullRequestByFastForwardInputDict(TypedDict):
    pull_request_id: str
    repository_name: str
    source_commit_id: NotRequired[str]
