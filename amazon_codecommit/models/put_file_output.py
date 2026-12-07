from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class PutFileOutput(SdkBaseModel):
    commit_id: str = Field(alias="commitId")
    """The full SHA ID of the commit that contains this file change."""

    blob_id: str = Field(alias="blobId")
    """The ID of the blob, which is its SHA-1 pointer."""

    tree_id: str = Field(alias="treeId")
    """The full SHA-1 pointer of the tree information for the commit that contains this file change."""


class PutFileOutputDict(TypedDict):
    commit_id: str
    blob_id: str
    tree_id: str
