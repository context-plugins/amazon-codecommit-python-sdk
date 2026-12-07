from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTarget(str, Enum):
    CODE_COMMIT_20150413_ASSOCIATE_APPROVAL_RULE_TEMPLATE_WITH_REPOSITORY = "CodeCommit_20150413.AssociateApprovalRuleTemplateWithRepository"

    __str__ = str.__str__


XAmzTargetOrStr: TypeAlias = Annotated[XAmzTarget | str, open_enum_validator(XAmzTarget)]
