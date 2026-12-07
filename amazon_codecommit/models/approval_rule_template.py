from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ApprovalRuleTemplate(SdkBaseModel):
    approval_rule_template_id: Optional[str] = Field(default=UNSET, alias="approvalRuleTemplateId")
    """The system-generated ID of the approval rule template."""

    approval_rule_template_name: Optional[str] = Field(default=UNSET, alias="approvalRuleTemplateName")
    """The name of the approval rule template."""

    approval_rule_template_description: Optional[str] = Field(default=UNSET, alias="approvalRuleTemplateDescription")
    """The description of the approval rule template."""

    approval_rule_template_content: Optional[str] = Field(default=UNSET, alias="approvalRuleTemplateContent")
    """The content of the approval rule template."""

    rule_content_sha256: Optional[str] = Field(default=UNSET, alias="ruleContentSha256")
    """The SHA-256 hash signature for the content of the approval rule template."""

    last_modified_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastModifiedDate")
    """The date the approval rule template was most recently changed, in timestamp format."""

    creation_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="creationDate")
    """The date the approval rule template was created, in timestamp format."""

    last_modified_user: Optional[str] = Field(default=UNSET, alias="lastModifiedUser")
    """The Amazon Resource Name (ARN) of the user who made the most recent changes to the approval rule template."""


class ApprovalRuleTemplateDict(TypedDict):
    approval_rule_template_id: NotRequired[str]
    approval_rule_template_name: NotRequired[str]
    approval_rule_template_description: NotRequired[str]
    approval_rule_template_content: NotRequired[str]
    rule_content_sha256: NotRequired[str]
    last_modified_date: NotRequired[RFC3339DateTime]
    creation_date: NotRequired[RFC3339DateTime]
    last_modified_user: NotRequired[str]
