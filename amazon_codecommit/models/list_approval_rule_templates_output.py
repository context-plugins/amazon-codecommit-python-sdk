from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListApprovalRuleTemplatesOutput(SdkBaseModel):
    approval_rule_template_names: Optional[list[str]] = Field(default=UNSET, alias="approvalRuleTemplateNames")
    """The names of all the approval rule templates found in the Amazon Web Services Region for your Amazon Web Services
    account."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """An enumeration token that allows the operation to batch the next results of the operation."""


class ListApprovalRuleTemplatesOutputDict(TypedDict):
    approval_rule_template_names: NotRequired[list[str]]
    next_token: NotRequired[str]
