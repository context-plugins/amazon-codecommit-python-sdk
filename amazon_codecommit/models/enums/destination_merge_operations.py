from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DestinationMergeOperations(str, Enum):
    """The operation on a file in the destination of a merge or pull request."""

    A = "A"
    M = "M"
    D = "D"

    __str__ = str.__str__


DestinationMergeOperationsOrStr: TypeAlias = Annotated[
    DestinationMergeOperations | str, open_enum_validator(DestinationMergeOperations)
]
