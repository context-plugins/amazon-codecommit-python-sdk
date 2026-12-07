from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsCodeCommitCommitApi(str, Enum):
    CODE_COMMIT_20150413_BATCH_GET_COMMITS = "CodeCommit_20150413.BatchGetCommits"

    __str__ = str.__str__


XAmzTargetAwsCodeCommitCommitApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsCodeCommitCommitApi | str, open_enum_validator(XAmzTargetAwsCodeCommitCommitApi)
]
