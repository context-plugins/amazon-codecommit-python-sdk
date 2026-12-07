from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class BatchAssociateApprovalRuleTemplateWithRepositoriesInput(SdkBaseModel):
    approval_rule_template_name: str = Field(alias="approvalRuleTemplateName")
    """The name of the template you want to associate with one or more repositories."""

    repository_names: list[str] = Field(alias="repositoryNames")
    """The names of the repositories you want to associate with the template. The length constraint limit is for each
    string in the array. The array itself can be empty."""


class BatchAssociateApprovalRuleTemplateWithRepositoriesInputDict(TypedDict):
    approval_rule_template_name: str
    repository_names: list[str]
