from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListRepositoriesForApprovalRuleTemplateOutput(SdkBaseModel):
    repository_names: Optional[list[str]] = Field(default=UNSET, alias="repositoryNames")
    """A list of repository names that are associated with the specified approval rule template."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """An enumeration token that allows the operation to batch the next results of the operation."""


class ListRepositoriesForApprovalRuleTemplateOutputDict(TypedDict):
    repository_names: NotRequired[list[str]]
    next_token: NotRequired[str]
