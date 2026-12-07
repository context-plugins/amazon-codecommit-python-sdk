from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteRepositoryInput(SdkBaseModel):
    repository_name: str = Field(alias="repositoryName")
    """The name of the repository to delete."""


class DeleteRepositoryInputDict(TypedDict):
    repository_name: str
