from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListBranchesInput(SdkBaseModel):
    repository_name: str = Field(alias="repositoryName")
    """The name of the repository that contains the branches."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """An enumeration token that allows the operation to batch the results."""


class ListBranchesInputDict(TypedDict):
    repository_name: str
    next_token: NotRequired[str]
