from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetRepository(str, Enum):
    CODE_COMMIT_20150413_GET_REPOSITORY = "CodeCommit_20150413.GetRepository"

    __str__ = str.__str__


XAmzTargetGetRepositoryOrStr: TypeAlias = Annotated[
    XAmzTargetGetRepository | str, open_enum_validator(XAmzTargetGetRepository)
]
