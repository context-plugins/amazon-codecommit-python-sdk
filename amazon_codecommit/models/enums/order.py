from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Order(str, Enum):
    """The order in which to sort the results of a list repositories operation."""

    ASCENDING = "ascending"
    DESCENDING = "descending"

    __str__ = str.__str__


OrderOrStr: TypeAlias = Annotated[Order | str, open_enum_validator(Order)]
