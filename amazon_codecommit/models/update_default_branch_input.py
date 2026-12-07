from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UpdateDefaultBranchInput(SdkBaseModel):
    repository_name: str = Field(alias="repositoryName")
    """The name of the repository for which you want to set or change the default branch."""

    default_branch_name: str = Field(alias="defaultBranchName")
    """The name of the branch to set as the default branch."""


class UpdateDefaultBranchInputDict(TypedDict):
    repository_name: str
    default_branch_name: str
