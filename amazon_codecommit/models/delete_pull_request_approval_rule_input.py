from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeletePullRequestApprovalRuleInput(SdkBaseModel):
    pull_request_id: str = Field(alias="pullRequestId")
    """The system-generated ID of the pull request that contains the approval rule you want to delete."""

    approval_rule_name: str = Field(alias="approvalRuleName")
    """The name of the approval rule you want to delete."""


class DeletePullRequestApprovalRuleInputDict(TypedDict):
    pull_request_id: str
    approval_rule_name: str
