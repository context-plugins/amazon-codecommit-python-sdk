from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .branch_info import BranchInfo, BranchInfoDict


class GetBranchOutput(SdkBaseModel):
    branch: Optional[BranchInfo] = UNSET


class GetBranchOutputDict(TypedDict):
    branch: NotRequired[BranchInfoDict]
