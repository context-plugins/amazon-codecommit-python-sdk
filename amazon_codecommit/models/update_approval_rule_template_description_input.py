from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UpdateApprovalRuleTemplateDescriptionInput(SdkBaseModel):
    approval_rule_template_name: str = Field(alias="approvalRuleTemplateName")
    """The name of the template for which you want to update the description."""

    approval_rule_template_description: str = Field(alias="approvalRuleTemplateDescription")
    """The updated description of the approval rule template."""


class UpdateApprovalRuleTemplateDescriptionInputDict(TypedDict):
    approval_rule_template_name: str
    approval_rule_template_description: str
