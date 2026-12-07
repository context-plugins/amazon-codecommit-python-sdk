from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .repository_trigger import RepositoryTrigger, RepositoryTriggerDict


class TestRepositoryTriggersInput(SdkBaseModel):
    repository_name: str = Field(alias="repositoryName")
    """The name of the repository in which to test the triggers."""

    triggers: list[RepositoryTrigger]
    """The list of triggers to test."""


class TestRepositoryTriggersInputDict(TypedDict):
    repository_name: str
    triggers: list[RepositoryTriggerDict]
