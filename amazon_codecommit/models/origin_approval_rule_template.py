from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class OriginApprovalRuleTemplate(SdkBaseModel):
    approval_rule_template_id: Optional[str] = Field(default=UNSET, alias="approvalRuleTemplateId")
    """The ID of the template that created the approval rule."""

    approval_rule_template_name: Optional[str] = Field(default=UNSET, alias="approvalRuleTemplateName")
    """The name of the template that created the approval rule."""


class OriginApprovalRuleTemplateDict(TypedDict):
    approval_rule_template_id: NotRequired[str]
    approval_rule_template_name: NotRequired[str]
