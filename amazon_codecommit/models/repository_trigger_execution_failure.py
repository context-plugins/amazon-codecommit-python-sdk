from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RepositoryTriggerExecutionFailure(SdkBaseModel):
    trigger: Optional[str] = UNSET
    """The name of the trigger that did not run."""

    failure_message: Optional[str] = Field(default=UNSET, alias="failureMessage")
    """Message information about the trigger that did not run."""


class RepositoryTriggerExecutionFailureDict(TypedDict):
    trigger: NotRequired[str]
    failure_message: NotRequired[str]
