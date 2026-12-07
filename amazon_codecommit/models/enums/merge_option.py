from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MergeOption(str, Enum):
    """The merge option or strategy you want to use to merge the code."""

    FAST_FORWARD_MERGE = "FAST_FORWARD_MERGE"
    SQUASH_MERGE = "SQUASH_MERGE"
    THREE_WAY_MERGE = "THREE_WAY_MERGE"

    __str__ = str.__str__


MergeOptionOrStr: TypeAlias = Annotated[MergeOption | str, open_enum_validator(MergeOption)]
