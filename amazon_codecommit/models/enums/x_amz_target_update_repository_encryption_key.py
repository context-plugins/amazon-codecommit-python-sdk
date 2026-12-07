from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateRepositoryEncryptionKey(str, Enum):
    CODE_COMMIT_20150413_UPDATE_REPOSITORY_ENCRYPTION_KEY = "CodeCommit_20150413.UpdateRepositoryEncryptionKey"

    __str__ = str.__str__


XAmzTargetUpdateRepositoryEncryptionKeyOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateRepositoryEncryptionKey | str, open_enum_validator(XAmzTargetUpdateRepositoryEncryptionKey)
]
