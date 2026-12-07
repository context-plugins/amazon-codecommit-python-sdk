from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateBranchInput(SdkBaseModel):
    repository_name: str = Field(alias="repositoryName")
    """The name of the repository in which you want to create the new branch."""

    branch_name: str = Field(alias="branchName")
    """The name of the new branch to create."""

    commit_id: str = Field(alias="commitId")
    """The ID of the commit to point the new branch to."""


class CreateBranchInputDict(TypedDict):
    repository_name: str
    branch_name: str
    commit_id: str
