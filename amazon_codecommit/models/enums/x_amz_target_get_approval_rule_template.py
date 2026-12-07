from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetApprovalRuleTemplate(str, Enum):
    CODE_COMMIT_20150413_GET_APPROVAL_RULE_TEMPLATE = "CodeCommit_20150413.GetApprovalRuleTemplate"

    __str__ = str.__str__


XAmzTargetGetApprovalRuleTemplateOrStr: TypeAlias = Annotated[
    XAmzTargetGetApprovalRuleTemplate | str, open_enum_validator(XAmzTargetGetApprovalRuleTemplate)
]
