from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AssociateApprovalRuleTemplateWithRepositoryInput(SdkBaseModel):
    approval_rule_template_name: str = Field(alias="approvalRuleTemplateName")
    """The name for the approval rule template."""

    repository_name: str = Field(alias="repositoryName")
    """The name of the repository that you want to associate with the template."""


class AssociateApprovalRuleTemplateWithRepositoryInputDict(TypedDict):
    approval_rule_template_name: str
    repository_name: str
