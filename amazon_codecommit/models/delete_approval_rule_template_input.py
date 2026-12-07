from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteApprovalRuleTemplateInput(SdkBaseModel):
    approval_rule_template_name: str = Field(alias="approvalRuleTemplateName")
    """The name of the approval rule template to delete."""


class DeleteApprovalRuleTemplateInputDict(TypedDict):
    approval_rule_template_name: str
