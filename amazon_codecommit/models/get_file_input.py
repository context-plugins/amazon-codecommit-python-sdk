from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetFileInput(SdkBaseModel):
    repository_name: str = Field(alias="repositoryName")
    """The name of the repository that contains the file."""

    commit_specifier: Optional[str] = Field(default=UNSET, alias="commitSpecifier")
    """The fully quaified reference that identifies the commit that contains the file. For example, you can specify a
    full commit ID, a tag, a branch name, or a reference such as refs/heads/main. If none is provided, the head commit
    is used."""

    file_path: str = Field(alias="filePath")
    """The fully qualified path to the file, including the full name and extension of the file. For example,
    /examples/file.md is the fully qualified path to a file named file.md in a folder named examples."""


class GetFileInputDict(TypedDict):
    repository_name: str
    commit_specifier: NotRequired[str]
    file_path: str
