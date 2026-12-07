from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListRepositoriesForApprovalRuleTemplate(str, Enum):
    CODE_COMMIT_20150413_LIST_REPOSITORIES_FOR_APPROVAL_RULE_TEMPLATE = "CodeCommit_20150413.ListRepositoriesForApprovalRuleTemplate"

    __str__ = str.__str__


XAmzTargetListRepositoriesForApprovalRuleTemplateOrStr: TypeAlias = Annotated[
    XAmzTargetListRepositoriesForApprovalRuleTemplate | str,
    open_enum_validator(XAmzTargetListRepositoriesForApprovalRuleTemplate),
]
