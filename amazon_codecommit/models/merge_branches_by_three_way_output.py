from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class MergeBranchesByThreeWayOutput(SdkBaseModel):
    commit_id: Optional[str] = Field(default=UNSET, alias="commitId")
    """The commit ID of the merge in the destination or target branch."""

    tree_id: Optional[str] = Field(default=UNSET, alias="treeId")
    """The tree ID of the merge in the destination or target branch."""


class MergeBranchesByThreeWayOutputDict(TypedDict):
    commit_id: NotRequired[str]
    tree_id: NotRequired[str]
