from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateApprovalRuleTemplateInput(SdkBaseModel):
    approval_rule_template_name: str = Field(alias="approvalRuleTemplateName")
    """The name of the approval rule template. Provide descriptive names, because this name is applied to the approval
    rules created automatically in associated repositories."""

    approval_rule_template_content: str = Field(alias="approvalRuleTemplateContent")
    """The content of the approval rule that is created on pull requests in associated repositories. If you specify one
    or more destination references (branches), approval rules are created in an associated repository only if their
    destination references (branches) match those specified in the template. When you create the content of the approval
    rule template, you can specify approvers in an approval pool in one of two ways: CodeCommitApprovers: This option
    only requires an Amazon Web Services account and a resource. It can be used for both IAM users and federated access
    users whose name matches the"""

    approval_rule_template_description: Optional[str] = Field(default=UNSET, alias="approvalRuleTemplateDescription")
    """The description of the approval rule template. Consider providing a description that explains what this template
    does and when it might be appropriate to associate it with repositories."""


class CreateApprovalRuleTemplateInputDict(TypedDict):
    approval_rule_template_name: str
    approval_rule_template_content: str
    approval_rule_template_description: NotRequired[str]
