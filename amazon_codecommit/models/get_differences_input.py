from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetDifferencesInput(SdkBaseModel):
    repository_name: str = Field(alias="repositoryName")
    """The name of the repository where you want to get differences."""

    before_commit_specifier: Optional[str] = Field(default=UNSET, alias="beforeCommitSpecifier")
    """The branch, tag, HEAD, or other fully qualified reference used to identify a commit (for example, the full commit
    ID). Optional. If not specified, all changes before the afterCommitSpecifier value are shown. If you do not use
    beforeCommitSpecifier in your request, consider limiting the results with maxResults."""

    after_commit_specifier: str = Field(alias="afterCommitSpecifier")
    """The branch, tag, HEAD, or other fully qualified reference used to identify a commit."""

    before_path: Optional[str] = Field(default=UNSET, alias="beforePath")
    """The file path in which to check for differences. Limits the results to this path. Can also be used to specify the
    previous name of a directory or folder. If beforePath and afterPath are not specified, differences are shown for all
    paths."""

    after_path: Optional[str] = Field(default=UNSET, alias="afterPath")
    """The file path in which to check differences. Limits the results to this path. Can also be used to specify the
    changed name of a directory or folder, if it has changed. If not specified, differences are shown for all paths."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """A non-zero, non-negative integer used to limit the number of returned results."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """An enumeration token that, when provided in a request, returns the next batch of the results."""


class GetDifferencesInputDict(TypedDict):
    repository_name: str
    before_commit_specifier: NotRequired[str]
    after_commit_specifier: str
    before_path: NotRequired[str]
    after_path: NotRequired[str]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
