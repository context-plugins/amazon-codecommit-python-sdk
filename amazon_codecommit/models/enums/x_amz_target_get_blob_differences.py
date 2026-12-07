from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetBlobDifferences(str, Enum):
    CODE_COMMIT_20150413_GET_BLOB_DIFFERENCES = "CodeCommit_20150413.GetBlobDifferences"

    __str__ = str.__str__


XAmzTargetGetBlobDifferencesOrStr: TypeAlias = Annotated[
    XAmzTargetGetBlobDifferences | str, open_enum_validator(XAmzTargetGetBlobDifferences)
]
