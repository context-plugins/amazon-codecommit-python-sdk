from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class MergeBranchesByFastForwardInput(SdkBaseModel):
    repository_name: str = Field(alias="repositoryName")
    """The name of the repository where you want to merge two branches."""

    source_commit_specifier: str = Field(alias="sourceCommitSpecifier")
    """The branch, tag, HEAD, or other fully qualified reference used to identify a commit (for example, a branch name
    or a full commit ID)."""

    destination_commit_specifier: str = Field(alias="destinationCommitSpecifier")
    """The branch, tag, HEAD, or other fully qualified reference used to identify a commit (for example, a branch name
    or a full commit ID)."""

    target_branch: Optional[str] = Field(default=UNSET, alias="targetBranch")
    """The branch where the merge is applied."""


class MergeBranchesByFastForwardInputDict(TypedDict):
    repository_name: str
    source_commit_specifier: str
    destination_commit_specifier: str
    target_branch: NotRequired[str]
