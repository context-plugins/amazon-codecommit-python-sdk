from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .repository_trigger import RepositoryTrigger, RepositoryTriggerDict


class PutRepositoryTriggersInput(SdkBaseModel):
    repository_name: str = Field(alias="repositoryName")
    """The name of the repository where you want to create or update the trigger."""

    triggers: list[RepositoryTrigger]
    """The JSON block of configuration information for each trigger."""


class PutRepositoryTriggersInputDict(TypedDict):
    repository_name: str
    triggers: list[RepositoryTriggerDict]
