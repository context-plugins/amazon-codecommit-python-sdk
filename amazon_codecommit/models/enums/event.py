from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Event(str, Enum):
    ALL = "all"
    UPDATE_REFERENCE = "updateReference"
    CREATE_REFERENCE = "createReference"
    DELETE_REFERENCE = "deleteReference"

    __str__ = str.__str__


EventOrStr: TypeAlias = Annotated[Event | str, open_enum_validator(Event)]
