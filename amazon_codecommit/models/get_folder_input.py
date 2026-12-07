from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetFolderInput(SdkBaseModel):
    repository_name: str = Field(alias="repositoryName")
    """The name of the repository."""

    commit_specifier: Optional[str] = Field(default=UNSET, alias="commitSpecifier")
    """A fully qualified reference used to identify a commit that contains the version of the folder's content to
    return. A fully qualified reference can be a commit ID, branch name, tag, or reference such as HEAD. If no specifier
    is provided, the folder content is returned as it exists in the HEAD commit."""

    folder_path: str = Field(alias="folderPath")
    """The fully qualified path to the folder whose contents are returned, including the folder name. For example,
    /examples is a fully-qualified path to a folder named examples that was created off of the root directory (/) of a
    repository."""


class GetFolderInputDict(TypedDict):
    repository_name: str
    commit_specifier: NotRequired[str]
    folder_path: str
