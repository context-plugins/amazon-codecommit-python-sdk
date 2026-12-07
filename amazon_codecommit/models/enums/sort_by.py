from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SortBy(str, Enum):
    """The criteria used to sort the results of a list repositories operation."""

    REPOSITORY_NAME = "repositoryName"
    LAST_MODIFIED_DATE = "lastModifiedDate"

    __str__ = str.__str__


SortByOrStr: TypeAlias = Annotated[SortBy | str, open_enum_validator(SortBy)]
