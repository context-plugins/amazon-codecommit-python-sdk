from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.destination_merge_operations import DestinationMergeOperationsOrStr
from .enums.source_merge_operations import SourceMergeOperationsOrStr


class MergeOperations(SdkBaseModel):
    source: Optional[SourceMergeOperationsOrStr] = UNSET
    """The operation (add, modify, or delete) on a file in the source of a merge or pull request."""

    destination: Optional[DestinationMergeOperationsOrStr] = UNSET
    """The operation on a file in the destination of a merge or pull request."""


class MergeOperationsDict(TypedDict):
    source: NotRequired[SourceMergeOperationsOrStr]
    destination: NotRequired[DestinationMergeOperationsOrStr]
