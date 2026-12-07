from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetRepositoryTriggersInput(SdkBaseModel):
    repository_name: str = Field(alias="repositoryName")
    """The name of the repository for which the trigger is configured."""


class GetRepositoryTriggersInputDict(TypedDict):
    repository_name: str
