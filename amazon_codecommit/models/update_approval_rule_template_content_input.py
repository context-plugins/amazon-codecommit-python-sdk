from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdateApprovalRuleTemplateContentInput(SdkBaseModel):
    approval_rule_template_name: str = Field(alias="approvalRuleTemplateName")
    """The name of the approval rule template where you want to update the content of the rule."""

    new_rule_content: str = Field(alias="newRuleContent")
    """The content that replaces the existing content of the rule. Content statements must be complete. You cannot
    provide only the changes."""

    existing_rule_content_sha256: Optional[str] = Field(default=UNSET, alias="existingRuleContentSha256")
    """The SHA-256 hash signature for the content of the approval rule. You can retrieve this information by using
    GetPullRequest."""


class UpdateApprovalRuleTemplateContentInputDict(TypedDict):
    approval_rule_template_name: str
    new_rule_content: str
    existing_rule_content_sha256: NotRequired[str]
