from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ReplacementType(str, Enum):
    """The replacement type to use when determining how to resolve the conflict."""

    KEEP_BASE = "KEEP_BASE"
    KEEP_SOURCE = "KEEP_SOURCE"
    KEEP_DESTINATION = "KEEP_DESTINATION"
    USE_NEW_CONTENT = "USE_NEW_CONTENT"

    __str__ = str.__str__


ReplacementTypeOrStr: TypeAlias = Annotated[ReplacementType | str, open_enum_validator(ReplacementType)]
