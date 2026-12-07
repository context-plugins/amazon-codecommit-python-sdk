from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateApprovalRuleTemplateContent(str, Enum):
    CODE_COMMIT_20150413_UPDATE_APPROVAL_RULE_TEMPLATE_CONTENT = "CodeCommit_20150413.UpdateApprovalRuleTemplateContent"

    __str__ = str.__str__


XAmzTargetUpdateApprovalRuleTemplateContentOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateApprovalRuleTemplateContent | str, open_enum_validator(XAmzTargetUpdateApprovalRuleTemplateContent)
]
