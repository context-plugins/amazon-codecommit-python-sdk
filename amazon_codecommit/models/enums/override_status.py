from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OverrideStatus(str, Enum):
    """The status of the override event."""

    OVERRIDE = "OVERRIDE"
    REVOKE = "REVOKE"

    __str__ = str.__str__


OverrideStatusOrStr: TypeAlias = Annotated[OverrideStatus | str, open_enum_validator(OverrideStatus)]
