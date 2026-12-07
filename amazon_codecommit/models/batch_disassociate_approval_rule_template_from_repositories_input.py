from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class BatchDisassociateApprovalRuleTemplateFromRepositoriesInput(SdkBaseModel):
    approval_rule_template_name: str = Field(alias="approvalRuleTemplateName")
    """The name of the template that you want to disassociate from one or more repositories."""

    repository_names: list[str] = Field(alias="repositoryNames")
    """The repository names that you want to disassociate from the approval rule template. The length constraint limit
    is for each string in the array. The array itself can be empty."""


class BatchDisassociateApprovalRuleTemplateFromRepositoriesInputDict(TypedDict):
    approval_rule_template_name: str
    repository_names: list[str]
