from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetApprovalRuleTemplateInput(SdkBaseModel):
    approval_rule_template_name: str = Field(alias="approvalRuleTemplateName")
    """The name of the approval rule template for which you want to get information."""


class GetApprovalRuleTemplateInputDict(TypedDict):
    approval_rule_template_name: str
