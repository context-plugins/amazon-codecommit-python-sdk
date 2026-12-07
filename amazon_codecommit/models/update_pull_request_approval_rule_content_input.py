from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdatePullRequestApprovalRuleContentInput(SdkBaseModel):
    pull_request_id: str = Field(alias="pullRequestId")
    """The system-generated ID of the pull request."""

    approval_rule_name: str = Field(alias="approvalRuleName")
    """The name of the approval rule you want to update."""

    existing_rule_content_sha256: Optional[str] = Field(default=UNSET, alias="existingRuleContentSha256")
    """The SHA-256 hash signature for the content of the approval rule. You can retrieve this information by using
    GetPullRequest."""

    new_rule_content: str = Field(alias="newRuleContent")
    """The updated content for the approval rule. When you update the content of the approval rule, you can specify
    approvers in an approval pool in one of two ways: CodeCommitApprovers: This option only requires an Amazon Web
    Services account and a resource. It can be used for both IAM users and federated access users whose name matches the
    provided resource name. This is a very powerful option that offers a great deal of flexibility. For example, if you
    specify the Amazon Web Services account 123456789012 and Mary_Major, all of the following are counted as approvals
    coming from that user: An IAM us"""


class UpdatePullRequestApprovalRuleContentInputDict(TypedDict):
    pull_request_id: str
    approval_rule_name: str
    existing_rule_content_sha256: NotRequired[str]
    new_rule_content: str
