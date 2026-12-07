from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MergeOptionMergeMetadata(str, Enum):
    """The merge strategy used in the merge."""

    FAST_FORWARD_MERGE = "FAST_FORWARD_MERGE"
    SQUASH_MERGE = "SQUASH_MERGE"
    THREE_WAY_MERGE = "THREE_WAY_MERGE"

    __str__ = str.__str__


MergeOptionMergeMetadataOrStr: TypeAlias = Annotated[
    MergeOptionMergeMetadata | str, open_enum_validator(MergeOptionMergeMetadata)
]
