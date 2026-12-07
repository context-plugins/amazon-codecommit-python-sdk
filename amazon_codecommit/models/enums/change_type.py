from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ChangeType(str, Enum):
    """Whether the change type of the difference is an addition (A), deletion (D), or modification (M)."""

    A = "A"
    M = "M"
    D = "D"

    __str__ = str.__str__


ChangeTypeOrStr: TypeAlias = Annotated[ChangeType | str, open_enum_validator(ChangeType)]
