from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ApprovalRuleEventMetadata(SdkBaseModel):
    approval_rule_name: Optional[str] = Field(default=UNSET, alias="approvalRuleName")
    """The name of the approval rule."""

    approval_rule_id: Optional[str] = Field(default=UNSET, alias="approvalRuleId")
    """The system-generated ID of the approval rule."""

    approval_rule_content: Optional[str] = Field(default=UNSET, alias="approvalRuleContent")
    """The content of the approval rule."""


class ApprovalRuleEventMetadataDict(TypedDict):
    approval_rule_name: NotRequired[str]
    approval_rule_id: NotRequired[str]
    approval_rule_content: NotRequired[str]
