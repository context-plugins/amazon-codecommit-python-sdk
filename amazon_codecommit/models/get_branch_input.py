from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetBranchInput(SdkBaseModel):
    repository_name: Optional[str] = Field(default=UNSET, alias="repositoryName")
    """The name of the repository that contains the branch for which you want to retrieve information."""

    branch_name: Optional[str] = Field(default=UNSET, alias="branchName")
    """The name of the branch for which you want to retrieve information."""


class GetBranchInputDict(TypedDict):
    repository_name: NotRequired[str]
    branch_name: NotRequired[str]
