from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RepositoryNameIdPair(SdkBaseModel):
    repository_name: Optional[str] = Field(default=UNSET, alias="repositoryName")
    """The name associated with the repository."""

    repository_id: Optional[str] = Field(default=UNSET, alias="repositoryId")
    """The ID associated with the repository."""


class RepositoryNameIdPairDict(TypedDict):
    repository_name: NotRequired[str]
    repository_id: NotRequired[str]
