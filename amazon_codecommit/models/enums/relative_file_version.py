from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RelativeFileVersion(str, Enum):
    """In a comparison of commits or a pull request, whether the change is in the before or after of that comparison."""

    BEFORE = "BEFORE"
    AFTER = "AFTER"

    __str__ = str.__str__


RelativeFileVersionOrStr: TypeAlias = Annotated[RelativeFileVersion | str, open_enum_validator(RelativeFileVersion)]
