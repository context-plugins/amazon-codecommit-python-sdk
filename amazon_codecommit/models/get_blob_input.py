from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetBlobInput(SdkBaseModel):
    repository_name: str = Field(alias="repositoryName")
    """The name of the repository that contains the blob."""

    blob_id: str = Field(alias="blobId")
    """The ID of the blob, which is its SHA-1 pointer."""


class GetBlobInputDict(TypedDict):
    repository_name: str
    blob_id: str
