from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .repository_trigger_execution_failure import (
    RepositoryTriggerExecutionFailure,
    RepositoryTriggerExecutionFailureDict,
)


class TestRepositoryTriggersOutput(SdkBaseModel):
    successful_executions: Optional[list[str]] = Field(default=UNSET, alias="successfulExecutions")
    """The list of triggers that were successfully tested. This list provides the names of the triggers that were
    successfully tested, separated by commas."""

    failed_executions: Optional[list[RepositoryTriggerExecutionFailure]] = Field(
        default=UNSET, alias="failedExecutions"
    )
    """The list of triggers that were not tested. This list provides the names of the triggers that could not be tested,
    separated by commas."""


class TestRepositoryTriggersOutputDict(TypedDict):
    successful_executions: NotRequired[list[str]]
    failed_executions: NotRequired[list[RepositoryTriggerExecutionFailureDict]]
