from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class IsBinaryFile(SdkBaseModel):
    source: Optional[bool] = UNSET
    """The binary or non-binary status of file in the source of a merge or pull request."""

    destination: Optional[bool] = UNSET
    """The binary or non-binary status of a file in the destination of a merge or pull request."""

    base: Optional[bool] = UNSET
    """The binary or non-binary status of a file in the base of a merge or pull request."""


class IsBinaryFileDict(TypedDict):
    source: NotRequired[bool]
    destination: NotRequired[bool]
    base: NotRequired[bool]
