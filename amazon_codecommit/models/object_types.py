from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.base_object_types import BaseObjectTypesOrStr
from .enums.destination_object_types import DestinationObjectTypesOrStr
from .enums.source_object_types import SourceObjectTypesOrStr


class ObjectTypes(SdkBaseModel):
    source: Optional[SourceObjectTypesOrStr] = UNSET
    """The type of the object in the source branch."""

    destination: Optional[DestinationObjectTypesOrStr] = UNSET
    """The type of the object in the destination branch."""

    base: Optional[BaseObjectTypesOrStr] = UNSET
    """The type of the object in the base commit of the merge."""


class ObjectTypesDict(TypedDict):
    source: NotRequired[SourceObjectTypesOrStr]
    destination: NotRequired[DestinationObjectTypesOrStr]
    base: NotRequired[BaseObjectTypesOrStr]
