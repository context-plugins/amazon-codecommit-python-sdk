from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .origin_approval_rule_template import OriginApprovalRuleTemplate, OriginApprovalRuleTemplateDict


class ApprovalRule(SdkBaseModel):
    approval_rule_id: Optional[str] = Field(default=UNSET, alias="approvalRuleId")
    """The system-generated ID of the approval rule."""

    approval_rule_name: Optional[str] = Field(default=UNSET, alias="approvalRuleName")
    """The name of the approval rule."""

    approval_rule_content: Optional[str] = Field(default=UNSET, alias="approvalRuleContent")
    """The content of the approval rule."""

    rule_content_sha256: Optional[str] = Field(default=UNSET, alias="ruleContentSha256")
    """The SHA-256 hash signature for the content of the approval rule."""

    last_modified_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastModifiedDate")
    """The date the approval rule was most recently changed, in timestamp format."""

    creation_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="creationDate")
    """The date the approval rule was created, in timestamp format."""

    last_modified_user: Optional[str] = Field(default=UNSET, alias="lastModifiedUser")
    """The Amazon Resource Name (ARN) of the user who made the most recent changes to the approval rule."""

    origin_approval_rule_template: Optional[OriginApprovalRuleTemplate] = Field(
        default=UNSET, alias="originApprovalRuleTemplate"
    )


class ApprovalRuleDict(TypedDict):
    approval_rule_id: NotRequired[str]
    approval_rule_name: NotRequired[str]
    approval_rule_content: NotRequired[str]
    rule_content_sha256: NotRequired[str]
    last_modified_date: NotRequired[RFC3339DateTime]
    creation_date: NotRequired[RFC3339DateTime]
    last_modified_user: NotRequired[str]
    origin_approval_rule_template: NotRequired[OriginApprovalRuleTemplateDict]
