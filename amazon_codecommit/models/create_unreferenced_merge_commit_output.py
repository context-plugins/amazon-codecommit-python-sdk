from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateUnreferencedMergeCommitOutput(SdkBaseModel):
    commit_id: Optional[str] = Field(default=UNSET, alias="commitId")
    """The full commit ID of the commit that contains your merge results."""

    tree_id: Optional[str] = Field(default=UNSET, alias="treeId")
    """The full SHA-1 pointer of the tree information for the commit that contains the merge results."""


class CreateUnreferencedMergeCommitOutputDict(TypedDict):
    commit_id: NotRequired[str]
    tree_id: NotRequired[str]
