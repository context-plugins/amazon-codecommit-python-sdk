from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .branch_info import BranchInfo, BranchInfoDict


class DeleteBranchOutput(SdkBaseModel):
    deleted_branch: Optional[BranchInfo] = Field(default=UNSET, alias="deletedBranch")


class DeleteBranchOutputDict(TypedDict):
    deleted_branch: NotRequired[BranchInfoDict]
