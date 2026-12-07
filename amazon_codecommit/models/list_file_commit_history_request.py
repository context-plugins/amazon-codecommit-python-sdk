from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListFileCommitHistoryRequest(SdkBaseModel):
    repository_name: str = Field(alias="repositoryName")
    """The name of the repository that contains the file."""

    commit_specifier: Optional[str] = Field(default=UNSET, alias="commitSpecifier")
    """The fully quaified reference that identifies the commit that contains the file. For example, you can specify a
    full commit ID, a tag, a branch name, or a reference such as refs/heads/main. If none is provided, the head commit
    is used."""

    file_path: str = Field(alias="filePath")
    """The full path of the file whose history you want to retrieve, including the name of the file."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """A non-zero, non-negative integer used to limit the number of returned results."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """An enumeration token that allows the operation to batch the results."""


class ListFileCommitHistoryRequestDict(TypedDict):
    repository_name: str
    commit_specifier: NotRequired[str]
    file_path: str
    max_results: NotRequired[int]
    next_token: NotRequired[str]
