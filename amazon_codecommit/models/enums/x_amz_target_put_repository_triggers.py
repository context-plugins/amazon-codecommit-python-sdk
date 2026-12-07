from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPutRepositoryTriggers(str, Enum):
    CODE_COMMIT_20150413_PUT_REPOSITORY_TRIGGERS = "CodeCommit_20150413.PutRepositoryTriggers"

    __str__ = str.__str__


XAmzTargetPutRepositoryTriggersOrStr: TypeAlias = Annotated[
    XAmzTargetPutRepositoryTriggers | str, open_enum_validator(XAmzTargetPutRepositoryTriggers)
]
