from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .repository_trigger import RepositoryTrigger, RepositoryTriggerDict


class GetRepositoryTriggersOutput(SdkBaseModel):
    configuration_id: Optional[str] = Field(default=UNSET, alias="configurationId")
    """The system-generated unique ID for the trigger."""

    triggers: Optional[list[RepositoryTrigger]] = UNSET
    """The JSON block of configuration information for each trigger."""


class GetRepositoryTriggersOutputDict(TypedDict):
    configuration_id: NotRequired[str]
    triggers: NotRequired[list[RepositoryTriggerDict]]
