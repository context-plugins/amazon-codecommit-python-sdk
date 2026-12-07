from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListAssociatedApprovalRuleTemplatesForRepositoryInput(SdkBaseModel):
    repository_name: str = Field(alias="repositoryName")
    """The name of the repository for which you want to list all associated approval rule templates."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """An enumeration token that, when provided in a request, returns the next batch of the results."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """A non-zero, non-negative integer used to limit the number of returned results."""


class ListAssociatedApprovalRuleTemplatesForRepositoryInputDict(TypedDict):
    repository_name: str
    next_token: NotRequired[str]
    max_results: NotRequired[int]
