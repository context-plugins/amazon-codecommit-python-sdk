from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetMergePullRequestBySquash(str, Enum):
    CODE_COMMIT_20150413_MERGE_PULL_REQUEST_BY_SQUASH = "CodeCommit_20150413.MergePullRequestBySquash"

    __str__ = str.__str__


XAmzTargetMergePullRequestBySquashOrStr: TypeAlias = Annotated[
    XAmzTargetMergePullRequestBySquash | str, open_enum_validator(XAmzTargetMergePullRequestBySquash)
]
