from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ConflictDetailLevel(str, Enum):
    """The level of conflict detail to use. If unspecified, the default FILE_LEVEL is used, which returns a
    not-mergeable result if the same file has differences in both branches. If LINE_LEVEL is specified, a conflict is
    considered not mergeable if the same file in both branches has differences on the same line."""

    FILE_LEVEL = "FILE_LEVEL"
    LINE_LEVEL = "LINE_LEVEL"

    __str__ = str.__str__


ConflictDetailLevelOrStr: TypeAlias = Annotated[ConflictDetailLevel | str, open_enum_validator(ConflictDetailLevel)]
