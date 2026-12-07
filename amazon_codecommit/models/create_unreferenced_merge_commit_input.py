from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .conflict_resolution import ConflictResolution, ConflictResolutionDict
from .enums.conflict_detail_level import ConflictDetailLevelOrStr
from .enums.conflict_resolution_strategy import ConflictResolutionStrategyOrStr
from .enums.merge_option import MergeOptionOrStr


class CreateUnreferencedMergeCommitInput(SdkBaseModel):
    repository_name: str = Field(alias="repositoryName")
    """The name of the repository where you want to create the unreferenced merge commit."""

    source_commit_specifier: str = Field(alias="sourceCommitSpecifier")
    """The branch, tag, HEAD, or other fully qualified reference used to identify a commit (for example, a branch name
    or a full commit ID)."""

    destination_commit_specifier: str = Field(alias="destinationCommitSpecifier")
    """The branch, tag, HEAD, or other fully qualified reference used to identify a commit (for example, a branch name
    or a full commit ID)."""

    merge_option: MergeOptionOrStr = Field(alias="mergeOption")
    """The merge option or strategy you want to use to merge the code."""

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

    author_name: Optional[str] = Field(default=UNSET, alias="authorName")
    """The name of the author who created the unreferenced commit. This information is used as both the author and
    committer for the commit."""

    email: Optional[str] = UNSET
    """The email address for the person who created the unreferenced commit."""

    commit_message: Optional[str] = Field(default=UNSET, alias="commitMessage")
    """The commit message for the unreferenced commit."""

    keep_empty_folders: Optional[bool] = Field(default=UNSET, alias="keepEmptyFolders")
    """If the commit contains deletions, whether to keep a folder or folder structure if the changes leave the folders
    empty. If this is specified as true, a .gitkeep file is created for empty folders. The default is false."""

    conflict_resolution: Optional[ConflictResolution] = Field(default=UNSET, alias="conflictResolution")


class CreateUnreferencedMergeCommitInputDict(TypedDict):
    repository_name: str
    source_commit_specifier: str
    destination_commit_specifier: str
    merge_option: MergeOptionOrStr
    conflict_detail_level: NotRequired[ConflictDetailLevelOrStr]
    conflict_resolution_strategy: NotRequired[ConflictResolutionStrategyOrStr]
    author_name: NotRequired[str]
    email: NotRequired[str]
    commit_message: NotRequired[str]
    keep_empty_folders: NotRequired[bool]
    conflict_resolution: NotRequired[ConflictResolutionDict]
