from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Type(str, Enum):
    """The type of change for this line. Possible values: CONTEXT – Unchanged line included for surrounding context. ADD
    – Line added in the after blob. DELETE – Line removed from the before blob."""

    CONTEXT = "CONTEXT"
    ADD = "ADD"
    DELETE = "DELETE"

    __str__ = str.__str__


TypeOrStr: TypeAlias = Annotated[Type | str, open_enum_validator(Type)]
