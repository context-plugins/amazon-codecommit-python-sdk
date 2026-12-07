from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsCodeCommitRepositoryTriggerApi(str, Enum):
    CODE_COMMIT_20150413_GET_REPOSITORY_TRIGGERS = "CodeCommit_20150413.GetRepositoryTriggers"

    __str__ = str.__str__


XAmzTargetAwsCodeCommitRepositoryTriggerApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsCodeCommitRepositoryTriggerApi | str, open_enum_validator(XAmzTargetAwsCodeCommitRepositoryTriggerApi)
]
