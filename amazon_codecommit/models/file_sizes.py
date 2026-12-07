from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FileSizes(SdkBaseModel):
    source: Optional[int] = UNSET
    """The size of a file in the source of a merge or pull request."""

    destination: Optional[int] = UNSET
    """The size of a file in the destination of a merge or pull request."""

    base: Optional[int] = UNSET
    """The size of a file in the base of a merge or pull request."""


class FileSizesDict(TypedDict):
    source: NotRequired[int]
    destination: NotRequired[int]
    base: NotRequired[int]
