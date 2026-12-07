from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteApprovalRuleTemplate(str, Enum):
    CODE_COMMIT_20150413_DELETE_APPROVAL_RULE_TEMPLATE = "CodeCommit_20150413.DeleteApprovalRuleTemplate"

    __str__ = str.__str__


XAmzTargetDeleteApprovalRuleTemplateOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteApprovalRuleTemplate | str, open_enum_validator(XAmzTargetDeleteApprovalRuleTemplate)
]
