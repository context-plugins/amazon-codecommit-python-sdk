from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ConflictResolutionStrategy(str, Enum):
    """Specifies which branch to use when resolving conflicts, or whether to attempt automatically merging two versions
    of a file. The default is NONE, which requires any conflicts to be resolved manually before the merge operation is
    successful."""

    NONE = "NONE"
    ACCEPT_SOURCE = "ACCEPT_SOURCE"
    ACCEPT_DESTINATION = "ACCEPT_DESTINATION"
    AUTOMERGE = "AUTOMERGE"

    __str__ = str.__str__


ConflictResolutionStrategyOrStr: TypeAlias = Annotated[
    ConflictResolutionStrategy | str, open_enum_validator(ConflictResolutionStrategy)
]
