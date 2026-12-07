from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SourceMergeOperations(str, Enum):
    """The operation (add, modify, or delete) on a file in the source of a merge or pull request."""

    A = "A"
    M = "M"
    D = "D"

    __str__ = str.__str__


SourceMergeOperationsOrStr: TypeAlias = Annotated[
    SourceMergeOperations | str, open_enum_validator(SourceMergeOperations)
]
