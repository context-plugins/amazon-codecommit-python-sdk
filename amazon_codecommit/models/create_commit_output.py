from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .file_metadata import FileMetadata, FileMetadataDict


class CreateCommitOutput(SdkBaseModel):
    commit_id: Optional[str] = Field(default=UNSET, alias="commitId")
    """The full commit ID of the commit that contains your committed file changes."""

    tree_id: Optional[str] = Field(default=UNSET, alias="treeId")
    """The full SHA-1 pointer of the tree information for the commit that contains the commited file changes."""

    files_added: Optional[list[FileMetadata]] = Field(default=UNSET, alias="filesAdded")
    """The files added as part of the committed file changes."""

    files_updated: Optional[list[FileMetadata]] = Field(default=UNSET, alias="filesUpdated")
    """The files updated as part of the commited file changes."""

    files_deleted: Optional[list[FileMetadata]] = Field(default=UNSET, alias="filesDeleted")
    """The files deleted as part of the committed file changes."""


class CreateCommitOutputDict(TypedDict):
    commit_id: NotRequired[str]
    tree_id: NotRequired[str]
    files_added: NotRequired[list[FileMetadataDict]]
    files_updated: NotRequired[list[FileMetadataDict]]
    files_deleted: NotRequired[list[FileMetadataDict]]
