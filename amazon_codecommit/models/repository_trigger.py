from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.event import EventOrStr


class RepositoryTrigger(SdkBaseModel):
    name: str
    """The name of the trigger."""

    destination_arn: str = Field(alias="destinationArn")
    """The ARN of the resource that is the target for a trigger (for example, the ARN of a topic in Amazon SNS)."""

    custom_data: Optional[str] = Field(default=UNSET, alias="customData")
    """Any custom data associated with the trigger to be included in the information sent to the target of the
    trigger."""

    branches: Optional[list[str]] = UNSET
    """The branches to be included in the trigger configuration. If you specify an empty array, the trigger applies to
    all branches. Although no content is required in the array, you must include the array itself."""

    events: list[EventOrStr]
    """The repository events that cause the trigger to run actions in another service, such as sending a notification
    through Amazon SNS. The valid value "all" cannot be used with any other values."""


class RepositoryTriggerDict(TypedDict):
    name: str
    destination_arn: str
    custom_data: NotRequired[str]
    branches: NotRequired[list[str]]
    events: list[EventOrStr]
