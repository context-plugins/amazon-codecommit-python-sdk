from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.override_status import OverrideStatusOrStr


class ApprovalRuleOverriddenEventMetadata(SdkBaseModel):
    revision_id: Optional[str] = Field(default=UNSET, alias="revisionId")
    """The revision ID of the pull request when the override event occurred."""

    override_status: Optional[OverrideStatusOrStr] = Field(default=UNSET, alias="overrideStatus")
    """The status of the override event."""


class ApprovalRuleOverriddenEventMetadataDict(TypedDict):
    revision_id: NotRequired[str]
    override_status: NotRequired[OverrideStatusOrStr]
