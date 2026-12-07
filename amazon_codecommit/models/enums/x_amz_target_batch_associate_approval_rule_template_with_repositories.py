from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetBatchAssociateApprovalRuleTemplateWithRepositories(str, Enum):
    CODE_COMMIT_20150413_BATCH_ASSOCIATE_APPROVAL_RULE_TEMPLATE_WITH_REPOSITORIES = "CodeCommit_20150413.BatchAssociateApprovalRuleTemplateWithRepositories"

    __str__ = str.__str__


XAmzTargetBatchAssociateApprovalRuleTemplateWithRepositoriesOrStr: TypeAlias = Annotated[
    XAmzTargetBatchAssociateApprovalRuleTemplateWithRepositories | str,
    open_enum_validator(XAmzTargetBatchAssociateApprovalRuleTemplateWithRepositories),
]
