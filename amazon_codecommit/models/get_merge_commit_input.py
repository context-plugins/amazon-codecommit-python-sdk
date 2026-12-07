from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.conflict_detail_level import ConflictDetailLevelOrStr
from .enums.conflict_resolution_strategy import ConflictResolutionStrategyOrStr


class GetMergeCommitInput(SdkBaseModel):
    repository_name: str = Field(alias="repositoryName")
    """The name of the repository that contains the merge commit about which you want to get information."""

    source_commit_specifier: str = Field(alias="sourceCommitSpecifier")
    """The branch, tag, HEAD, or other fully qualified reference used to identify a commit (for example, a branch name
    or a full commit ID)."""

    destination_commit_specifier: str = Field(alias="destinationCommitSpecifier")
    """The branch, tag, HEAD, or other fully qualified reference used to identify a commit (for example, a branch name
    or a full commit ID)."""

    conflict_detail_level: Optional[ConflictDetailLevelOrStr] = Field(default=UNSET, alias="conflictDetailLevel")
    """The level of conflict detail to use. If unspecified, the default FILE_LEVEL is used, which returns a
    not-mergeable result if the same file has differences in both branches. If LINE_LEVEL is specified, a conflict is
    considered not mergeable if the same file in both branches has differences on the same line."""

    conflict_resolution_strategy: Optional[ConflictResolutionStrategyOrStr] = Field(
        default=UNSET, alias="conflictResolutionStrategy"
    )
    """Specifies which branch to use when resolving conflicts, or whether to attempt automatically merging two versions
    of a file. The default is NONE, which requires any conflicts to be resolved manually before the merge operation is
    successful."""


class GetMergeCommitInputDict(TypedDict):
    repository_name: str
    source_commit_specifier: str
    destination_commit_specifier: str
    conflict_detail_level: NotRequired[ConflictDetailLevelOrStr]
    conflict_resolution_strategy: NotRequired[ConflictResolutionStrategyOrStr]
