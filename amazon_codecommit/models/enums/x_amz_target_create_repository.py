from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateRepository(str, Enum):
    CODE_COMMIT_20150413_CREATE_REPOSITORY = "CodeCommit_20150413.CreateRepository"

    __str__ = str.__str__


XAmzTargetCreateRepositoryOrStr: TypeAlias = Annotated[
    XAmzTargetCreateRepository | str, open_enum_validator(XAmzTargetCreateRepository)
]
