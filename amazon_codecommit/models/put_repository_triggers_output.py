from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PutRepositoryTriggersOutput(SdkBaseModel):
    configuration_id: Optional[str] = Field(default=UNSET, alias="configurationId")
    """The system-generated unique ID for the create or update operation."""


class PutRepositoryTriggersOutputDict(TypedDict):
    configuration_id: NotRequired[str]
