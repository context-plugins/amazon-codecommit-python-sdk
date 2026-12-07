from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.merge_option_merge_metadata import MergeOptionMergeMetadataOrStr


class MergeMetadata(SdkBaseModel):
    is_merged: Optional[bool] = Field(default=UNSET, alias="isMerged")
    """A Boolean value indicating whether the merge has been made."""

    merged_by: Optional[str] = Field(default=UNSET, alias="mergedBy")
    """The Amazon Resource Name (ARN) of the user who merged the branches."""

    merge_commit_id: Optional[str] = Field(default=UNSET, alias="mergeCommitId")
    """The commit ID for the merge commit, if any."""

    merge_option: Optional[MergeOptionMergeMetadataOrStr] = Field(default=UNSET, alias="mergeOption")
    """The merge strategy used in the merge."""


class MergeMetadataDict(TypedDict):
    is_merged: NotRequired[bool]
    merged_by: NotRequired[str]
    merge_commit_id: NotRequired[str]
    merge_option: NotRequired[MergeOptionMergeMetadataOrStr]
