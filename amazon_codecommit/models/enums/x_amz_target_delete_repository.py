from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteRepository(str, Enum):
    CODE_COMMIT_20150413_DELETE_REPOSITORY = "CodeCommit_20150413.DeleteRepository"

    __str__ = str.__str__


XAmzTargetDeleteRepositoryOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteRepository | str, open_enum_validator(XAmzTargetDeleteRepository)
]
