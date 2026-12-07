from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .conflict_resolution import ConflictResolution, ConflictResolutionDict
from .enums.conflict_detail_level import ConflictDetailLevelOrStr
from .enums.conflict_resolution_strategy import ConflictResolutionStrategyOrStr


class MergeBranchesByThreeWayInput(SdkBaseModel):
    repository_name: str = Field(alias="repositoryName")
    """The name of the repository where you want to merge two branches."""

    source_commit_specifier: str = Field(alias="sourceCommitSpecifier")
    """The branch, tag, HEAD, or other fully qualified reference used to identify a commit (for example, a branch name
    or a full commit ID)."""

    destination_commit_specifier: str = Field(alias="destinationCommitSpecifier")
    """The branch, tag, HEAD, or other fully qualified reference used to identify a commit (for example, a branch name
    or a full commit ID)."""

    target_branch: Optional[str] = Field(default=UNSET, alias="targetBranch")
    """The branch where the merge is applied."""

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
    """The name of the author who created the commit. This information is used as both the author and committer for the
    commit."""

    email: Optional[str] = UNSET
    """The email address of the person merging the branches. This information is used in the commit information for the
    merge."""

    commit_message: Optional[str] = Field(default=UNSET, alias="commitMessage")
    """The commit message to include in the commit information for the merge."""

    keep_empty_folders: Optional[bool] = Field(default=UNSET, alias="keepEmptyFolders")
    """If the commit contains deletions, whether to keep a folder or folder structure if the changes leave the folders
    empty. If true, a .gitkeep file is created for empty folders. The default is false."""

    conflict_resolution: Optional[ConflictResolution] = Field(default=UNSET, alias="conflictResolution")


class MergeBranchesByThreeWayInputDict(TypedDict):
    repository_name: str
    source_commit_specifier: str
    destination_commit_specifier: str
    target_branch: NotRequired[str]
    conflict_detail_level: NotRequired[ConflictDetailLevelOrStr]
    conflict_resolution_strategy: NotRequired[ConflictResolutionStrategyOrStr]
    author_name: NotRequired[str]
    email: NotRequired[str]
    commit_message: NotRequired[str]
    keep_empty_folders: NotRequired[bool]
    conflict_resolution: NotRequired[ConflictResolutionDict]
