from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .approval_rule_template import ApprovalRuleTemplate, ApprovalRuleTemplateDict


class UpdateApprovalRuleTemplateDescriptionOutput(SdkBaseModel):
    approval_rule_template: ApprovalRuleTemplate = Field(alias="approvalRuleTemplate")


class UpdateApprovalRuleTemplateDescriptionOutputDict(TypedDict):
    approval_rule_template: ApprovalRuleTemplateDict
