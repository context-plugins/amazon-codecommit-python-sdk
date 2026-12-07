from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class BatchGetCommitsInput(SdkBaseModel):
    commit_ids: list[str] = Field(alias="commitIds")
    """The full commit IDs of the commits to get information about. You must supply the full SHA IDs of each commit. You
    cannot use shortened SHA IDs."""

    repository_name: str = Field(alias="repositoryName")
    """The name of the repository that contains the commits."""


class BatchGetCommitsInputDict(TypedDict):
    commit_ids: list[str]
    repository_name: str
