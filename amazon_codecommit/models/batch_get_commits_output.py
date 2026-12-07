from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .batch_get_commits_error import BatchGetCommitsError, BatchGetCommitsErrorDict
from .commit import Commit, CommitDict


class BatchGetCommitsOutput(SdkBaseModel):
    commits: Optional[list[Commit]] = UNSET
    """An array of commit data type objects, each of which contains information about a specified commit."""

    errors: Optional[list[BatchGetCommitsError]] = UNSET
    """Returns any commit IDs for which information could not be found. For example, if one of the commit IDs was a
    shortened SHA ID or that commit was not found in the specified repository, the ID returns an error object with more
    information."""


class BatchGetCommitsOutputDict(TypedDict):
    commits: NotRequired[list[CommitDict]]
    errors: NotRequired[list[BatchGetCommitsErrorDict]]
