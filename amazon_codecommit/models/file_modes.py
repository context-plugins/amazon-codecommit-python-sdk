from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.base import BaseOrStr
from .enums.destination import DestinationOrStr
from .enums.source import SourceOrStr


class FileModes(SdkBaseModel):
    source: Optional[SourceOrStr] = UNSET
    """The file mode of a file in the source of a merge or pull request."""

    destination: Optional[DestinationOrStr] = UNSET
    """The file mode of a file in the destination of a merge or pull request."""

    base: Optional[BaseOrStr] = UNSET
    """The file mode of a file in the base of a merge or pull request."""


class FileModesDict(TypedDict):
    source: NotRequired[SourceOrStr]
    destination: NotRequired[DestinationOrStr]
    base: NotRequired[BaseOrStr]
