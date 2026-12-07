from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .diff_hunk import DiffHunk, DiffHunkDict


class GetBlobDifferencesOutput(SdkBaseModel):
    hunks: list[DiffHunk]
    """An ordered list of diff hunks. Each hunk represents a contiguous run of changed and adjacent context lines. The
    list is empty when the blobs are identical or when the content is binary. The list is also empty when a paginated
    request has already returned all hunks in earlier pages, in which case NextToken is also null."""

    is_binary: bool = Field(alias="isBinary")
    """Specifies whether the operation treated the diff content as binary. When true, the operation does not compute a
    line-level diff and hunks is empty."""

    before_blob_size: Optional[int] = Field(default=UNSET, alias="beforeBlobSize")
    """The size, in bytes, of the blob identified by beforeBlobId. Returns 0 when you do not specify beforeBlobId."""

    after_blob_size: int = Field(alias="afterBlobSize")
    """The size, in bytes, of the blob identified by afterBlobId."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """An enumeration token that can be used in a request to return the next batch of DiffHunk entries. null when the
    response contains the final page of the diff."""


class GetBlobDifferencesOutputDict(TypedDict):
    hunks: list[DiffHunkDict]
    is_binary: bool
    before_blob_size: NotRequired[int]
    after_blob_size: int
    next_token: NotRequired[str]
