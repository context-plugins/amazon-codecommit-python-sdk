from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetBlobDifferencesInput(SdkBaseModel):
    repository_name: str = Field(alias="repositoryName")
    """The name of the repository that contains the blobs to compare."""

    after_blob_id: str = Field(alias="afterBlobId")
    """The ID of the "after" (destination) blob in the diff. Typically the value of afterBlob.blobId from a Difference
    object returned by GetDifferences."""

    before_blob_id: Optional[str] = Field(default=UNSET, alias="beforeBlobId")
    """The ID of the "before" (source) blob in the diff. Typically the value of beforeBlob.blobId from a Difference
    object returned by GetDifferences. If you do not specify a value, the operation returns a diff against an empty
    before-state. This is equivalent to treating the file as newly added."""

    context_lines: Optional[int] = Field(default=UNSET, alias="contextLines")
    """The number of unchanged lines of context to include before and after each block of changes in a hunk. Valid
    values are 0 through 20. Defaults to 3."""

    ignore_whitespace: Optional[bool] = Field(default=UNSET, alias="ignoreWhitespace")
    """Specifies whether to ignore whitespace-only changes when computing the diff. When true, the operation treats
    lines that differ only in whitespace as unchanged. Defaults to false."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of DiffHunk entries to return in a single response page. Defaults to 100."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """An enumeration token that returns the next batch of results when present in a request."""


class GetBlobDifferencesInputDict(TypedDict):
    repository_name: str
    after_blob_id: str
    before_blob_id: NotRequired[str]
    context_lines: NotRequired[int]
    ignore_whitespace: NotRequired[bool]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
