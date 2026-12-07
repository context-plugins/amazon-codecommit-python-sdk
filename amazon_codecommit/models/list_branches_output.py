from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListBranchesOutput(SdkBaseModel):
    branches: Optional[list[str]] = UNSET
    """The list of branch names."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """An enumeration token that returns the batch of the results."""


class ListBranchesOutputDict(TypedDict):
    branches: NotRequired[list[str]]
    next_token: NotRequired[str]
