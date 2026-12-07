from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeletePullRequestApprovalRuleOutput(SdkBaseModel):
    approval_rule_id: str = Field(alias="approvalRuleId")
    """The ID of the deleted approval rule. If the approval rule was deleted in an earlier API call, the response is 200
    OK without content."""


class DeletePullRequestApprovalRuleOutputDict(TypedDict):
    approval_rule_id: str
