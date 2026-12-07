from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDisassociateApprovalRuleTemplateFromRepository(str, Enum):
    CODE_COMMIT_20150413_DISASSOCIATE_APPROVAL_RULE_TEMPLATE_FROM_REPOSITORY = "CodeCommit_20150413.DisassociateApprovalRuleTemplateFromRepository"

    __str__ = str.__str__


XAmzTargetDisassociateApprovalRuleTemplateFromRepositoryOrStr: TypeAlias = Annotated[
    XAmzTargetDisassociateApprovalRuleTemplateFromRepository | str,
    open_enum_validator(XAmzTargetDisassociateApprovalRuleTemplateFromRepository),
]
