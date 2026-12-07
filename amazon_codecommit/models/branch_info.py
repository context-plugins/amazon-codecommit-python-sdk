from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BranchInfo(SdkBaseModel):
    branch_name: Optional[str] = Field(default=UNSET, alias="branchName")
    """The name of the branch."""

    commit_id: Optional[str] = Field(default=UNSET, alias="commitId")
    """The ID of the last commit made to the branch."""


class BranchInfoDict(TypedDict):
    branch_name: NotRequired[str]
    commit_id: NotRequired[str]
