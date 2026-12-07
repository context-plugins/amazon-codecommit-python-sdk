from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .delete_file_entry import DeleteFileEntry, DeleteFileEntryDict
from .put_file_entry import PutFileEntry, PutFileEntryDict
from .set_file_mode_entry import SetFileModeEntry, SetFileModeEntryDict


class CreateCommitInput(SdkBaseModel):
    repository_name: str = Field(alias="repositoryName")
    """The name of the repository where you create the commit."""

    branch_name: str = Field(alias="branchName")
    """The name of the branch where you create the commit."""

    parent_commit_id: Optional[str] = Field(default=UNSET, alias="parentCommitId")
    """The ID of the commit that is the parent of the commit you create. Not required if this is an empty repository."""

    author_name: Optional[str] = Field(default=UNSET, alias="authorName")
    """The name of the author who created the commit. This information is used as both the author and committer for the
    commit."""

    email: Optional[str] = UNSET
    """The email address of the person who created the commit."""

    commit_message: Optional[str] = Field(default=UNSET, alias="commitMessage")
    """The commit message you want to include in the commit. Commit messages are limited to 256 KB. If no message is
    specified, a default message is used."""

    keep_empty_folders: Optional[bool] = Field(default=UNSET, alias="keepEmptyFolders")
    """If the commit contains deletions, whether to keep a folder or folder structure if the changes leave the folders
    empty. If true, a ..gitkeep file is created for empty folders. The default is false."""

    put_files: Optional[list[PutFileEntry]] = Field(default=UNSET, alias="putFiles")
    """The files to add or update in this commit."""

    delete_files: Optional[list[DeleteFileEntry]] = Field(default=UNSET, alias="deleteFiles")
    """The files to delete in this commit. These files still exist in earlier commits."""

    set_file_modes: Optional[list[SetFileModeEntry]] = Field(default=UNSET, alias="setFileModes")
    """The file modes to update for files in this commit."""


class CreateCommitInputDict(TypedDict):
    repository_name: str
    branch_name: str
    parent_commit_id: NotRequired[str]
    author_name: NotRequired[str]
    email: NotRequired[str]
    commit_message: NotRequired[str]
    keep_empty_folders: NotRequired[bool]
    put_files: NotRequired[list[PutFileEntryDict]]
    delete_files: NotRequired[list[DeleteFileEntryDict]]
    set_file_modes: NotRequired[list[SetFileModeEntryDict]]
