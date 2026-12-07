from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateApprovalRuleTemplate(str, Enum):
    CODE_COMMIT_20150413_CREATE_APPROVAL_RULE_TEMPLATE = "CodeCommit_20150413.CreateApprovalRuleTemplate"

    __str__ = str.__str__


XAmzTargetCreateApprovalRuleTemplateOrStr: TypeAlias = Annotated[
    XAmzTargetCreateApprovalRuleTemplate | str, open_enum_validator(XAmzTargetCreateApprovalRuleTemplate)
]
