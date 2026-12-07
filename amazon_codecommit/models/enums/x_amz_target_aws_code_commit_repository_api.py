from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsCodeCommitRepositoryApi(str, Enum):
    CODE_COMMIT_20150413_BATCH_GET_REPOSITORIES = "CodeCommit_20150413.BatchGetRepositories"

    __str__ = str.__str__


XAmzTargetAwsCodeCommitRepositoryApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsCodeCommitRepositoryApi | str, open_enum_validator(XAmzTargetAwsCodeCommitRepositoryApi)
]
