from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateApprovalRuleTemplateName(str, Enum):
    CODE_COMMIT_20150413_UPDATE_APPROVAL_RULE_TEMPLATE_NAME = "CodeCommit_20150413.UpdateApprovalRuleTemplateName"

    __str__ = str.__str__


XAmzTargetUpdateApprovalRuleTemplateNameOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateApprovalRuleTemplateName | str, open_enum_validator(XAmzTargetUpdateApprovalRuleTemplateName)
]
