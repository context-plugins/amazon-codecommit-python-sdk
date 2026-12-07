from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .repository_name_id_pair import RepositoryNameIdPair, RepositoryNameIdPairDict


class ListRepositoriesOutput(SdkBaseModel):
    repositories: Optional[list[RepositoryNameIdPair]] = UNSET
    """Lists the repositories called by the list repositories operation."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """An enumeration token that allows the operation to batch the results of the operation. Batch sizes are 1,000 for
    list repository operations. When the client sends the token back to CodeCommit, another page of 1,000 records is
    retrieved."""


class ListRepositoriesOutputDict(TypedDict):
    repositories: NotRequired[list[RepositoryNameIdPairDict]]
    next_token: NotRequired[str]
