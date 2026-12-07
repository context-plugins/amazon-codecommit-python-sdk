from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListRepositoriesForApprovalRuleTemplateInput(SdkBaseModel):
    approval_rule_template_name: str = Field(alias="approvalRuleTemplateName")
    """The name of the approval rule template for which you want to list repositories that are associated with that
    template."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """An enumeration token that, when provided in a request, returns the next batch of the results."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """A non-zero, non-negative integer used to limit the number of returned results."""


class ListRepositoriesForApprovalRuleTemplateInputDict(TypedDict):
    approval_rule_template_name: str
    next_token: NotRequired[str]
    max_results: NotRequired[int]
