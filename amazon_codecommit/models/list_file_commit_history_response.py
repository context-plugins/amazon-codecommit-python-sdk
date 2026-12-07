from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .file_version import FileVersion, FileVersionDict


class ListFileCommitHistoryResponse(SdkBaseModel):
    revision_dag: list[FileVersion] = Field(alias="revisionDag")
    """An array of FileVersion objects that form a directed acyclic graph (DAG) of the changes to the file made by the
    commits that changed the file."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """An enumeration token that can be used to return the next batch of results."""


class ListFileCommitHistoryResponseDict(TypedDict):
    revision_dag: list[FileVersionDict]
    next_token: NotRequired[str]
