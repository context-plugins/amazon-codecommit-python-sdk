from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListApprovalRuleTemplates(str, Enum):
    CODE_COMMIT_20150413_LIST_APPROVAL_RULE_TEMPLATES = "CodeCommit_20150413.ListApprovalRuleTemplates"

    __str__ = str.__str__


XAmzTargetListApprovalRuleTemplatesOrStr: TypeAlias = Annotated[
    XAmzTargetListApprovalRuleTemplates | str, open_enum_validator(XAmzTargetListApprovalRuleTemplates)
]
