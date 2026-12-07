from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateApprovalRuleTemplateDescription(str, Enum):
    CODE_COMMIT_20150413_UPDATE_APPROVAL_RULE_TEMPLATE_DESCRIPTION = "CodeCommit_20150413.UpdateApprovalRuleTemplateDescription"

    __str__ = str.__str__


XAmzTargetUpdateApprovalRuleTemplateDescriptionOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateApprovalRuleTemplateDescription | str,
    open_enum_validator(XAmzTargetUpdateApprovalRuleTemplateDescription),
]
