from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetTestRepositoryTriggers(str, Enum):
    CODE_COMMIT_20150413_TEST_REPOSITORY_TRIGGERS = "CodeCommit_20150413.TestRepositoryTriggers"

    __str__ = str.__str__


XAmzTargetTestRepositoryTriggersOrStr: TypeAlias = Annotated[
    XAmzTargetTestRepositoryTriggers | str, open_enum_validator(XAmzTargetTestRepositoryTriggers)
]
