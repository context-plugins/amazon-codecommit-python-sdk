from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MergeOptionGetMergeOptionsOutput(str, Enum):
    FAST_FORWARD_MERGE = "FAST_FORWARD_MERGE"
    SQUASH_MERGE = "SQUASH_MERGE"
    THREE_WAY_MERGE = "THREE_WAY_MERGE"

    __str__ = str.__str__


MergeOptionGetMergeOptionsOutputOrStr: TypeAlias = Annotated[
    MergeOptionGetMergeOptionsOutput | str, open_enum_validator(MergeOptionGetMergeOptionsOutput)
]
