from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.conflict_detail_level import ConflictDetailLevelOrStr
from .enums.conflict_resolution_strategy import ConflictResolutionStrategyOrStr
from .enums.merge_option import MergeOptionOrStr


class BatchDescribeMergeConflictsInput(SdkBaseModel):
    repository_name: str = Field(alias="repositoryName")
    """The name of the repository that contains the merge conflicts you want to review."""

    destination_commit_specifier: str = Field(alias="destinationCommitSpecifier")
    """The branch, tag, HEAD, or other fully qualified reference used to identify a commit (for example, a branch name
    or a full commit ID)."""

    source_commit_specifier: str = Field(alias="sourceCommitSpecifier")
    """The branch, tag, HEAD, or other fully qualified reference used to identify a commit (for example, a branch name
    or a full commit ID)."""

    merge_option: MergeOptionOrStr = Field(alias="mergeOption")
    """The merge option or strategy you want to use to merge the code."""

    max_merge_hunks: Optional[int] = Field(default=UNSET, alias="maxMergeHunks")
    """The maximum number of merge hunks to include in the output."""

    max_conflict_files: Optional[int] = Field(default=UNSET, alias="maxConflictFiles")
    """The maximum number of files to include in the output."""

    file_paths: Optional[list[str]] = Field(default=UNSET, alias="filePaths")
    """The path of the target files used to describe the conflicts. If not specified, the default is all conflict
    files."""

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

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """An enumeration token that, when provided in a request, returns the next batch of the results."""


class BatchDescribeMergeConflictsInputDict(TypedDict):
    repository_name: str
    destination_commit_specifier: str
    source_commit_specifier: str
    merge_option: MergeOptionOrStr
    max_merge_hunks: NotRequired[int]
    max_conflict_files: NotRequired[int]
    file_paths: NotRequired[list[str]]
    conflict_detail_level: NotRequired[ConflictDetailLevelOrStr]
    conflict_resolution_strategy: NotRequired[ConflictResolutionStrategyOrStr]
    next_token: NotRequired[str]
