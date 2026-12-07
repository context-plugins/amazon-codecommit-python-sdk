from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsCodeCommitMergeConflictApi(str, Enum):
    CODE_COMMIT_20150413_BATCH_DESCRIBE_MERGE_CONFLICTS = "CodeCommit_20150413.BatchDescribeMergeConflicts"

    __str__ = str.__str__


XAmzTargetAwsCodeCommitMergeConflictApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsCodeCommitMergeConflictApi | str, open_enum_validator(XAmzTargetAwsCodeCommitMergeConflictApi)
]
