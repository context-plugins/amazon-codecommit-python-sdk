from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteFileOutput(SdkBaseModel):
    commit_id: str = Field(alias="commitId")
    """The full commit ID of the commit that contains the change that deletes the file."""

    blob_id: str = Field(alias="blobId")
    """The blob ID removed from the tree as part of deleting the file."""

    tree_id: str = Field(alias="treeId")
    """The full SHA-1 pointer of the tree information for the commit that contains the delete file change."""

    file_path: str = Field(alias="filePath")
    """The fully qualified path to the file to be deleted, including the full name and extension of that file."""


class DeleteFileOutputDict(TypedDict):
    commit_id: str
    blob_id: str
    tree_id: str
    file_path: str
