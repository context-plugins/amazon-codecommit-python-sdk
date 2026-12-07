from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.file_mode_put_file_input import FileModePutFileInputOrStr


class PutFileInput(SdkBaseModel):
    repository_name: str = Field(alias="repositoryName")
    """The name of the repository where you want to add or update the file."""

    branch_name: str = Field(alias="branchName")
    """The name of the branch where you want to add or update the file. If this is an empty repository, this branch is
    created."""

    file_content: str = Field(alias="fileContent")
    """The content of the file, in binary object format."""

    file_path: str = Field(alias="filePath")
    """The name of the file you want to add or update, including the relative path to the file in the repository. If the
    path does not currently exist in the repository, the path is created as part of adding the file."""

    file_mode: Optional[FileModePutFileInputOrStr] = Field(default=UNSET, alias="fileMode")
    """The file mode permissions of the blob. Valid file mode permissions are listed here."""

    parent_commit_id: Optional[str] = Field(default=UNSET, alias="parentCommitId")
    """The full commit ID of the head commit in the branch where you want to add or update the file. If this is an empty
    repository, no commit ID is required. If this is not an empty repository, a commit ID is required. The commit ID
    must match the ID of the head commit at the time of the operation. Otherwise, an error occurs, and the file is not
    added or updated."""

    commit_message: Optional[str] = Field(default=UNSET, alias="commitMessage")
    """A message about why this file was added or updated. Although it is optional, a message makes the commit history
    for your repository more useful."""

    name: Optional[str] = UNSET
    """The name of the person adding or updating the file. Although it is optional, a name makes the commit history for
    your repository more useful."""

    email: Optional[str] = UNSET
    """An email address for the person adding or updating the file."""


class PutFileInputDict(TypedDict):
    repository_name: str
    branch_name: str
    file_content: str
    file_path: str
    file_mode: NotRequired[FileModePutFileInputOrStr]
    parent_commit_id: NotRequired[str]
    commit_message: NotRequired[str]
    name: NotRequired[str]
    email: NotRequired[str]
