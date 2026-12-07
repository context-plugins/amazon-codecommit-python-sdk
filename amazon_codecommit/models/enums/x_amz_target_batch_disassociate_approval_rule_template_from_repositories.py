from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetBatchDisassociateApprovalRuleTemplateFromRepositories(str, Enum):
    CODE_COMMIT_20150413_BATCH_DISASSOCIATE_APPROVAL_RULE_TEMPLATE_FROM_REPOSITORIES = "CodeCommit_20150413.BatchDisassociateApprovalRuleTemplateFromRepositories"

    __str__ = str.__str__


XAmzTargetBatchDisassociateApprovalRuleTemplateFromRepositoriesOrStr: TypeAlias = Annotated[
    XAmzTargetBatchDisassociateApprovalRuleTemplateFromRepositories | str,
    open_enum_validator(XAmzTargetBatchDisassociateApprovalRuleTemplateFromRepositories),
]
