from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteRepositoryOutput(SdkBaseModel):
    repository_id: Optional[str] = Field(default=UNSET, alias="repositoryId")
    """The ID of the repository that was deleted."""


class DeleteRepositoryOutputDict(TypedDict):
    repository_id: NotRequired[str]
