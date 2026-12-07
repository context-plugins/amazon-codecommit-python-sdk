from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .file import File, FileDict
from .folder import Folder, FolderDict
from .sub_module import SubModule, SubModuleDict
from .symbolic_link import SymbolicLink, SymbolicLinkDict


class GetFolderOutput(SdkBaseModel):
    commit_id: str = Field(alias="commitId")
    """The full commit ID used as a reference for the returned version of the folder content."""

    folder_path: str = Field(alias="folderPath")
    """The fully qualified path of the folder whose contents are returned."""

    tree_id: Optional[str] = Field(default=UNSET, alias="treeId")
    """The full SHA-1 pointer of the tree information for the commit that contains the folder."""

    sub_folders: Optional[list[Folder]] = Field(default=UNSET, alias="subFolders")
    """The list of folders that exist under the specified folder, if any."""

    files: Optional[list[File]] = UNSET
    """The list of files in the specified folder, if any."""

    symbolic_links: Optional[list[SymbolicLink]] = Field(default=UNSET, alias="symbolicLinks")
    """The list of symbolic links to other files and folders in the specified folder, if any."""

    sub_modules: Optional[list[SubModule]] = Field(default=UNSET, alias="subModules")
    """The list of submodules in the specified folder, if any."""


class GetFolderOutputDict(TypedDict):
    commit_id: str
    folder_path: str
    tree_id: NotRequired[str]
    sub_folders: NotRequired[list[FolderDict]]
    files: NotRequired[list[FileDict]]
    symbolic_links: NotRequired[list[SymbolicLinkDict]]
    sub_modules: NotRequired[list[SubModuleDict]]
