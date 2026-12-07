from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DisassociateApprovalRuleTemplateFromRepositoryInput(SdkBaseModel):
    approval_rule_template_name: str = Field(alias="approvalRuleTemplateName")
    """The name of the approval rule template to disassociate from a specified repository."""

    repository_name: str = Field(alias="repositoryName")
    """The name of the repository you want to disassociate from the template."""


class DisassociateApprovalRuleTemplateFromRepositoryInputDict(TypedDict):
    approval_rule_template_name: str
    repository_name: str
