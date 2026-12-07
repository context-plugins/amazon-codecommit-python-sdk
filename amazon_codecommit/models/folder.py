from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Folder(SdkBaseModel):
    tree_id: Optional[str] = Field(default=UNSET, alias="treeId")
    """The full SHA-1 pointer of the tree information for the commit that contains the folder."""

    absolute_path: Optional[str] = Field(default=UNSET, alias="absolutePath")
    """The fully qualified path of the folder in the repository."""

    relative_path: Optional[str] = Field(default=UNSET, alias="relativePath")
    """The relative path of the specified folder from the folder where the query originated."""


class FolderDict(TypedDict):
    tree_id: NotRequired[str]
    absolute_path: NotRequired[str]
    relative_path: NotRequired[str]
