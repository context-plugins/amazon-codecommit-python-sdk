from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListAssociatedApprovalRuleTemplatesForRepository(str, Enum):
    CODE_COMMIT_20150413_LIST_ASSOCIATED_APPROVAL_RULE_TEMPLATES_FOR_REPOSITORY = "CodeCommit_20150413.ListAssociatedApprovalRuleTemplatesForRepository"

    __str__ = str.__str__


XAmzTargetListAssociatedApprovalRuleTemplatesForRepositoryOrStr: TypeAlias = Annotated[
    XAmzTargetListAssociatedApprovalRuleTemplatesForRepository | str,
    open_enum_validator(XAmzTargetListAssociatedApprovalRuleTemplatesForRepository),
]
