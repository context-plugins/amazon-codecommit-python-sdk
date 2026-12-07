from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteApprovalRuleTemplateOutput(SdkBaseModel):
    approval_rule_template_id: str = Field(alias="approvalRuleTemplateId")
    """The system-generated ID of the deleted approval rule template. If the template has been previously deleted, the
    only response is a 200 OK."""


class DeleteApprovalRuleTemplateOutputDict(TypedDict):
    approval_rule_template_id: str
