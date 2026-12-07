from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetRepositoryInput(SdkBaseModel):
    repository_name: str = Field(alias="repositoryName")
    """The name of the repository to get information about."""


class GetRepositoryInputDict(TypedDict):
    repository_name: str
