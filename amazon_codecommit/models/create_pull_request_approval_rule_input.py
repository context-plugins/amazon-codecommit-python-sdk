from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreatePullRequestApprovalRuleInput(SdkBaseModel):
    pull_request_id: str = Field(alias="pullRequestId")
    """The system-generated ID of the pull request for which you want to create the approval rule."""

    approval_rule_name: str = Field(alias="approvalRuleName")
    """The name for the approval rule."""

    approval_rule_content: str = Field(alias="approvalRuleContent")
    """The content of the approval rule, including the number of approvals needed and the structure of an approval pool
    defined for approvals, if any. For more information about approval pools, see the CodeCommit User Guide. When you
    create the content of the approval rule, you can specify approvers in an approval pool in one of two ways:
    CodeCommitApprovers: This option only requires an Amazon Web Services account and a resource. It can be used for
    both IAM users and federated access users whose name matches the provided resource name. This is a very powerful
    option that offers a great deal of flexi"""


class CreatePullRequestApprovalRuleInputDict(TypedDict):
    pull_request_id: str
    approval_rule_name: str
    approval_rule_content: str
