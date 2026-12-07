from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UpdateApprovalRuleTemplateNameInput(SdkBaseModel):
    old_approval_rule_template_name: str = Field(alias="oldApprovalRuleTemplateName")
    """The current name of the approval rule template."""

    new_approval_rule_template_name: str = Field(alias="newApprovalRuleTemplateName")
    """The new name you want to apply to the approval rule template."""


class UpdateApprovalRuleTemplateNameInputDict(TypedDict):
    old_approval_rule_template_name: str
    new_approval_rule_template_name: str
