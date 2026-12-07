from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .batch_get_repositories_error import BatchGetRepositoriesError, BatchGetRepositoriesErrorDict
from .repository_metadata import RepositoryMetadata, RepositoryMetadataDict


class BatchGetRepositoriesOutput(SdkBaseModel):
    repositories: Optional[list[RepositoryMetadata]] = UNSET
    """A list of repositories returned by the batch get repositories operation."""

    repositories_not_found: Optional[list[str]] = Field(default=UNSET, alias="repositoriesNotFound")
    """Returns a list of repository names for which information could not be found."""

    errors: Optional[list[BatchGetRepositoriesError]] = UNSET
    """Returns information about any errors returned when attempting to retrieve information about the repositories."""


class BatchGetRepositoriesOutputDict(TypedDict):
    repositories: NotRequired[list[RepositoryMetadataDict]]
    repositories_not_found: NotRequired[list[str]]
    errors: NotRequired[list[BatchGetRepositoriesErrorDict]]
