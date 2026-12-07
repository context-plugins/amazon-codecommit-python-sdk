from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .approval_rule import ApprovalRule, ApprovalRuleDict


class UpdatePullRequestApprovalRuleContentOutput(SdkBaseModel):
    approval_rule: ApprovalRule = Field(alias="approvalRule")


class UpdatePullRequestApprovalRuleContentOutputDict(TypedDict):
    approval_rule: ApprovalRuleDict
