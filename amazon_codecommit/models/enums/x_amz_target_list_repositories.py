from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListRepositories(str, Enum):
    CODE_COMMIT_20150413_LIST_REPOSITORIES = "CodeCommit_20150413.ListRepositories"

    __str__ = str.__str__


XAmzTargetListRepositoriesOrStr: TypeAlias = Annotated[
    XAmzTargetListRepositories | str, open_enum_validator(XAmzTargetListRepositories)
]
