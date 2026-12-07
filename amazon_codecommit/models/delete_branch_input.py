from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteBranchInput(SdkBaseModel):
    repository_name: str = Field(alias="repositoryName")
    """The name of the repository that contains the branch to be deleted."""

    branch_name: str = Field(alias="branchName")
    """The name of the branch to delete."""


class DeleteBranchInputDict(TypedDict):
    repository_name: str
    branch_name: str
