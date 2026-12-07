from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .commit import Commit, CommitDict


class FileVersion(SdkBaseModel):
    commit: Optional[Commit] = UNSET
    blob_id: Optional[str] = Field(default=UNSET, alias="blobId")
    """The blob ID of the object that represents the content of the file in this version."""

    path: Optional[str] = UNSET
    """The name and path of the file at which this blob is indexed which contains the data for this version of the file.
    This value will vary between file versions if a file is renamed or if its path changes."""

    revision_children: Optional[list[str]] = Field(default=UNSET, alias="revisionChildren")
    """An array of commit IDs that contain more recent versions of this file. If there are no additional versions of the
    file, this array will be empty."""


class FileVersionDict(TypedDict):
    commit: NotRequired[CommitDict]
    blob_id: NotRequired[str]
    path: NotRequired[str]
    revision_children: NotRequired[list[str]]
