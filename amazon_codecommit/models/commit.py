from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .user_info import UserInfo, UserInfoDict


class Commit(SdkBaseModel):
    commit_id: Optional[str] = Field(default=UNSET, alias="commitId")
    """The full SHA ID of the specified commit."""

    tree_id: Optional[str] = Field(default=UNSET, alias="treeId")
    """Tree information for the specified commit."""

    parents: Optional[list[str]] = UNSET
    """A list of parent commits for the specified commit. Each parent commit ID is the full commit ID."""

    message: Optional[str] = UNSET
    """The commit message associated with the specified commit."""

    author: Optional[UserInfo] = UNSET
    committer: Optional[UserInfo] = UNSET
    additional_data: Optional[str] = Field(default=UNSET, alias="additionalData")
    """Any other data associated with the specified commit."""


class CommitDict(TypedDict):
    commit_id: NotRequired[str]
    tree_id: NotRequired[str]
    parents: NotRequired[list[str]]
    message: NotRequired[str]
    author: NotRequired[UserInfoDict]
    committer: NotRequired[UserInfoDict]
    additional_data: NotRequired[str]
