from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .conflict_resolution import ConflictResolution, ConflictResolutionDict
from .enums.conflict_detail_level import ConflictDetailLevelOrStr
from .enums.conflict_resolution_strategy import ConflictResolutionStrategyOrStr


class MergePullRequestByThreeWayInput(SdkBaseModel):
    pull_request_id: str = Field(alias="pullRequestId")
    """The system-generated ID of the pull request. To get this ID, use ListPullRequests."""

    repository_name: str = Field(alias="repositoryName")
    """The name of the repository where the pull request was created."""

    source_commit_id: Optional[str] = Field(default=UNSET, alias="sourceCommitId")
    """The full commit ID of the original or updated commit in the pull request source branch. Pass this value if you
    want an exception thrown if the current commit ID of the tip of the source branch does not match this commit ID."""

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

    commit_message: Optional[str] = Field(default=UNSET, alias="commitMessage")
    """The commit message to include in the commit information for the merge."""

    author_name: Optional[str] = Field(default=UNSET, alias="authorName")
    """The name of the author who created the commit. This information is used as both the author and committer for the
    commit."""

    email: Optional[str] = UNSET
    """The email address of the person merging the branches. This information is used in the commit information for the
    merge."""

    keep_empty_folders: Optional[bool] = Field(default=UNSET, alias="keepEmptyFolders")
    """If the commit contains deletions, whether to keep a folder or folder structure if the changes leave the folders
    empty. If true, a .gitkeep file is created for empty folders. The default is false."""

    conflict_resolution: Optional[ConflictResolution] = Field(default=UNSET, alias="conflictResolution")


class MergePullRequestByThreeWayInputDict(TypedDict):
    pull_request_id: str
    repository_name: str
    source_commit_id: NotRequired[str]
    conflict_detail_level: NotRequired[ConflictDetailLevelOrStr]
    conflict_resolution_strategy: NotRequired[ConflictResolutionStrategyOrStr]
    commit_message: NotRequired[str]
    author_name: NotRequired[str]
    email: NotRequired[str]
    keep_empty_folders: NotRequired[bool]
    conflict_resolution: NotRequired[ConflictResolutionDict]
