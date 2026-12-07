from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .repository_metadata import RepositoryMetadata, RepositoryMetadataDict


class GetRepositoryOutput(SdkBaseModel):
    repository_metadata: Optional[RepositoryMetadata] = Field(default=UNSET, alias="repositoryMetadata")


class GetRepositoryOutputDict(TypedDict):
    repository_metadata: NotRequired[RepositoryMetadataDict]
