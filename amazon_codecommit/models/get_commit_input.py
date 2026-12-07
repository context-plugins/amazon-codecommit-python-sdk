from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetCommitInput(SdkBaseModel):
    repository_name: str = Field(alias="repositoryName")
    """The name of the repository to which the commit was made."""

    commit_id: str = Field(alias="commitId")
    """The commit ID. Commit IDs are the full SHA ID of the commit."""


class GetCommitInputDict(TypedDict):
    repository_name: str
    commit_id: str
