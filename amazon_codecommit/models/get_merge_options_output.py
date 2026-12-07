from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.merge_option_get_merge_options_output import MergeOptionGetMergeOptionsOutputOrStr


class GetMergeOptionsOutput(SdkBaseModel):
    merge_options: list[MergeOptionGetMergeOptionsOutputOrStr] = Field(alias="mergeOptions")
    """The merge option or strategy used to merge the code."""

    source_commit_id: str = Field(alias="sourceCommitId")
    """The commit ID of the source commit specifier that was used in the merge evaluation."""

    destination_commit_id: str = Field(alias="destinationCommitId")
    """The commit ID of the destination commit specifier that was used in the merge evaluation."""

    base_commit_id: str = Field(alias="baseCommitId")
    """The commit ID of the merge base."""


class GetMergeOptionsOutputDict(TypedDict):
    merge_options: list[MergeOptionGetMergeOptionsOutputOrStr]
    source_commit_id: str
    destination_commit_id: str
    base_commit_id: str
